"""Read a foreign repository across turns, partial installations and unavailable transports."""

import base64
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "read_skill.py"
spec = importlib.util.spec_from_file_location("read_skill", SCRIPT)
reader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reader)
ENTRY = "packages/team A/вход[1].md"
BRANCH = "design/stable"
SHA = "a" * 40


class GitReadTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.repo = self.root / "foreign-source"
        self.repo.mkdir()
        self.git("init", "-q", "-b", BRANCH)
        self.git("config", "user.name", "reader fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.file = self.repo / ENTRY
        self.file.parent.mkdir(parents=True)
        self.first = self.commit(b"original\r\n")

    def git(self, *args):
        return subprocess.check_output(("git", "-C", str(self.repo), *args))

    def commit(self, data):
        self.file.write_bytes(data)
        self.git("-c", "core.autocrlf=false", "add", ".")
        self.git("-c", "commit.gpgsign=false", "commit", "-qm", "fixture")
        return self.git("rev-parse", "HEAD").decode().strip()

    def invoke(self, *options, path=ENTRY, ref=BRANCH, source=None, check=True):
        return subprocess.run((sys.executable, "-B", str(SCRIPT), "--source",
                               source or self.repo.as_uri(), "--ref", ref, path, *options),
                              capture_output=True, check=check, cwd=self.root)

    def read(self, *options, **kwargs):
        result = self.invoke(*options, **kwargs)
        return result.stdout, json.loads(result.stderr)

    def test_two_turns_follow_the_configured_branch_and_ignore_worktree(self):
        first, receipt = self.read("--repo", str(self.repo))
        self.assertEqual((first, receipt["observed_revision"]), (b"original\r\n", self.first))
        self.assertEqual(receipt["ref"], "refs/heads/" + BRANCH)
        second = self.commit("новая версия".encode())
        self.file.write_bytes(b"uncommitted")
        data, receipt = self.read("--repo", str(self.file.parent))
        self.assertEqual(data, "новая версия".encode())
        self.assertEqual((receipt["observed_revision"], receipt["revision"]), (second, second))
        self.assertEqual((receipt["ref_source"], receipt["source"]), ("git-ls-remote", "git-object"))
        self.assertEqual(receipt["sha256"], hashlib.sha256(data).hexdigest())
        old, receipt = self.read("--revision", self.first, "--repo", str(self.repo))
        self.assertEqual(old, first)
        self.assertEqual((receipt["revision"], receipt["observed_revision"], receipt["selection"]),
                         (self.first, second, "explicit"))

    def test_standalone_git_read_and_tag_resolution(self):
        self.git("-c", "tag.gpgsign=false", "tag", "-am", "release", "v1")
        second = self.commit(b"latest")
        for ref, sha, expected in (("refs/tags/v1", self.first, b"original\r\n"),
                                   ("HEAD", second, b"latest")):
            with self.subTest(ref=ref):
                data, receipt = self.read(ref=ref)
                self.assertEqual(data, expected)
                self.assertEqual((receipt["revision"], receipt["source"]), (sha, "git-fetch"))

    def test_offline_installed_read_requires_exact_identity_and_bytes(self):
        data, prior = self.read()
        cached = self.root / "installed.md"
        cached.write_bytes(data)
        receipt_file = self.root / "receipt.json"
        self.repo.rename(self.root / "offline")
        options = ("--offline-known", self.first, "--cached-file", str(cached), "--receipt", str(receipt_file))
        receipt_file.write_text(json.dumps(prior))
        self.assertEqual(self.invoke(check=False).stdout, b"")
        data, receipt = self.read(*options)
        self.assertEqual(data, cached.read_bytes())
        self.assertEqual((receipt["selection"], receipt["freshness"], receipt["observed_revision"]),
                         ("offline-known", "unverified", None))
        self.assertEqual(receipt["source"], "receipt-checked-file")
        for change in ({"repository": "file:///other"}, {"ref": "refs/heads/other"},
                       {"path": "other.md"}, {"revision": "b" * 40}, {"sha256": "0" * 64}):
            with self.subTest(change=change):
                receipt_file.write_text(json.dumps({**prior, **change}))
                rejected = self.invoke(*options, check=False)
                self.assertEqual(rejected.stdout, b"")
                self.assertNotEqual(rejected.returncode, 0)
        receipt_file.write_text(json.dumps(prior))
        cached.write_bytes(b"stale installation")
        self.assertIn(b"digest", self.invoke(*options, check=False).stderr)

    def test_offline_object_store_and_explicit_pin(self):
        object_store = self.repo.rename(self.root / "offline")
        data, receipt = self.read("--revision", self.first, "--repo", str(object_store))
        self.assertEqual(data, b"original\r\n")
        self.assertEqual((receipt["freshness"], receipt["source"]), ("unverified", "git-object"))
        self.assertIn(b"offline read requires", self.invoke("--offline-known", self.first, check=False).stderr)

    def test_missing_ref_or_file_does_not_replay_stale_content(self):
        for kwargs in ({"ref": "absent"}, {"path": "absent.md"}, {"path": "packages/team A"}):
            with self.subTest(kwargs=kwargs):
                resp = self.invoke("--offline-known", self.first, "--repo", str(self.repo), check=False, **kwargs)
                self.assertNotEqual(resp.returncode, 0)
                self.assertEqual(resp.stdout, b"")

    def test_rejects_unsafe_paths_refs_and_sources(self):
        for kwargs in ({"path": "../SKILL.md"}, {"path": "/tmp/file"}, {"path": "bad\\name"},
                       {"ref": "release^{tree}"}, {"ref": "refs/remotes/origin/x"},
                       {"source": "ext::helper"}, {"source": "https://user:token@example.invalid/repo"}):
            with self.subTest(kwargs=kwargs):
                self.assertEqual(self.invoke(check=False, **kwargs).returncode, 2)

    def test_connector_observation_is_distinct_and_binds_bytes_to_pin(self):
        self.file.write_bytes(b"stale install")
        data, receipt = self.read("--connector-head", self.first, "--repo", str(self.repo),
                                  source="https://example.invalid/another/repo.git")
        self.assertEqual(data, b"original\r\n")
        self.assertEqual((receipt["freshness"], receipt["ref_source"]), ("connector-reported", "caller-connector"))
        self.assertEqual(receipt["observed_revision"], self.first)


class ApiReadTests(unittest.TestCase):
    def test_github_https_without_git_resolves_configured_tag_and_reads_commit(self):
        source = "https://github.com/example/elsewhere.git"
        document = "точный текст\n".encode()
        digest = hashlib.sha1(f"blob {len(document)}\0".encode() + document).hexdigest()
        target = {"sha": SHA, "type": "commit"}
        annotated_tag = "b" * 40
        records = [
            {"ref": "refs/tags/v2", "object": {"type": "tag", "sha": annotated_tag}},
            {"object": target},
            {"path": ENTRY, "type": "file", "sha": digest, "encoding": "base64",
             "content": base64.b64encode(document).decode()},
        ]
        responses = [io.BytesIO(json.dumps(v).encode()) for v in records]
        with patch.object(reader, "command", side_effect=FileNotFoundError), \
             patch.object(reader, "urlopen", side_effect=responses) as requests:
            pin, route = reader.live_ref(source, "refs/tags/v2")
            data, origin = reader.content_at(source, None, pin, ENTRY, True)
        self.assertEqual((pin, route, data, origin), (SHA, "github-https", document, "github-https"))
        prefix = "https://api.github.com/repos/example/elsewhere/"
        self.assertEqual([call.args[0].full_url for call in requests.call_args_list],
                         [prefix + "git/ref/tags/v2", prefix + "git/tags/" + annotated_tag,
                          prefix + "contents/" + reader.quote(ENTRY) + "?ref=" + SHA])

    def test_github_rejects_invalid_returned_blob(self):
        item = {"type": "file", "path": ENTRY, "sha": "0" * 40,
                "encoding": "base64", "content": "QQ=="}
        with patch.object(reader, "github", return_value=(json.dumps(item), "github-cli")), \
             self.assertRaisesRegex(ValueError, "do not match"):
            reader.github_file("example/elsewhere", SHA, ENTRY)


if __name__ == "__main__":
    unittest.main()
