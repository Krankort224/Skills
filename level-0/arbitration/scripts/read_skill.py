#!/usr/bin/env python3
"""Read a UTF-8 file from the current Git branch; record commits as evidence."""

import argparse
import base64
import hashlib
from http.client import HTTPException
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.error import HTTPError
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen


TIMEOUT = 15
SHA = re.compile(r"(?:[a-fA-F0-9]{40}|[a-fA-F0-9]{64})\Z")


def revision(value):
    if not SHA.fullmatch(value):
        raise argparse.ArgumentTypeError("expected a full Git commit ID")
    return value.lower()


def source_url(value):
    if Path(value).is_absolute():
        return Path(value).as_uri()
    try:
        url = urlsplit(value)
        if (url.scheme in {"file", "https", "http", "ssh", "git"} and url.path
                and (url.hostname or url.scheme == "file") and url.password is None
                and (url.username is None or url.scheme == "ssh")
                and not url.query and not url.fragment and not any(c.isspace() for c in value)):
            return value
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("expected a credential-free Git URL or an absolute repository path")


def ref_name(value):
    if value == "HEAD":
        return value
    ref = value if value.startswith("refs/") else f"refs/heads/{value}"
    if (not ref.startswith(("refs/heads/", "refs/tags/")) or ref.endswith(".")
            or ".." in ref or "@{" in ref or re.search(r"[\x00-\x20\x7f~^:?*\[\\]", ref)
            or any(not part or part.startswith(".") or part.endswith(".lock") for part in ref.split("/"))):
        raise argparse.ArgumentTypeError("expected HEAD, a branch, refs/heads/... or refs/tags/...")
    return ref


def repository_path(value):
    if (any(part in {"", ".", ".."} for part in value.split("/"))
            or any(c in value for c in "\\:")
            or any(ord(c) < 32 or ord(c) == 127 for c in value)):
        raise argparse.ArgumentTypeError("expected a file path relative to the source repository")
    return value


def command(*args):
    return subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True,
                          timeout=TIMEOUT, check=True,
                          env={**os.environ, "GIT_TERMINAL_PROMPT": "0",
                               "GIT_NO_LAZY_FETCH": "1", "GH_PROMPT_DISABLED": "1"}).stdout


def github_repo(source):
    url = urlsplit(source)
    path = url.path.strip("/")
    if path.endswith(".git"):
        path = path[:-4]
    if (url.scheme in {"https", "http", "ssh", "git"} and url.hostname == "github.com"
            and url.port is None and re.fullmatch(r"[\w.-]+/[\w.-]+", path, re.ASCII)):
        return path
    return None


def github(endpoint, accept="application/vnd.github+json"):
    try:
        return command("gh", "api", "--hostname", "github.com", "-H", f"Accept: {accept}",
                       endpoint), "github-cli"
    except (OSError, subprocess.SubprocessError):
        request = Request("https://api.github.com/" + endpoint,
                          headers={"Accept": accept, "User-Agent": "git-skill-reader",
                                   "Cache-Control": "no-cache"})
        with urlopen(request, timeout=TIMEOUT) as response:
            return response.read(), "github-https"


def github_ref(repository, ref):
    prefix = "repos/" + repository
    if ref == "HEAD":
        metadata, _ = github(prefix)
        ref = "refs/heads/" + json.loads(metadata)["default_branch"]
    try:
        data, route = github(f"{prefix}/git/ref/{quote(ref[5:])}")
    except HTTPError as exc:
        if exc.code == 404:
            # An inaccessible private repository can also return 404.
            github(prefix)
            raise ValueError(f"repository has no {ref}") from exc
        raise
    result = json.loads(data)
    if not isinstance(result, dict) or result.get("ref") != ref:
        raise ValueError("unexpected ref in repository response")
    target = result.get("object")
    while isinstance(target, dict) and SHA.fullmatch(str(target.get("sha"))):
        if target.get("type") == "commit":
            return target["sha"], route
        if target.get("type") != "tag":
            break
        body, route = github(f"{prefix}/git/tags/{target['sha']}")
        target = json.loads(body).get("object")
    raise ValueError("configured ref did not identify a commit")


def live_ref(source, ref):
    peeled = ref + "^{}"
    try:
        rows = command("git", "ls-remote", "--exit-code", "--", source, ref, peeled)
    except subprocess.CalledProcessError as exc:
        if exc.returncode == 2:
            raise ValueError(f"remote has no {ref}") from exc
    except (OSError, subprocess.SubprocessError):
        pass
    else:
        matches = {}
        for line in rows.decode("utf-8").splitlines():
            sha, name = line.split("\t", 1)
            if name in (ref, peeled) and SHA.fullmatch(sha):
                matches[name] = sha
        if ref not in matches:
            raise ValueError(f"remote did not return the exact ref {ref}")
        return matches.get(peeled, matches[ref]), "git-ls-remote"
    repository = github_repo(source)
    if not repository:
        raise OSError("Git could not contact the configured source")
    return github_ref(repository, ref)


def git_file(repo, sha, path):
    prefix = ("git", "--no-replace-objects", "--literal-pathspecs", "-C", str(repo))
    if command(*prefix, "cat-file", "-t", sha).strip() != b"commit":
        raise ValueError("selected revision is not a commit")
    row = command(*prefix, "ls-tree", "--full-tree", "-z", sha, "--", path)
    if not row.startswith((b"100644 blob ", b"100755 blob ")):
        raise ValueError(f"{path} is not a regular file at {sha}")
    oid = row.split(b"\t", 1)[0].split()[2]
    return command(*prefix, "cat-file", "blob", oid)


def github_file(repository, sha, path):
    prefix = f"repos/{repository}"
    body, route = github(f"{prefix}/contents/{quote(path)}?ref={quote(sha, safe='')}",
                         "application/vnd.github.object+json")
    file = json.loads(body)
    if (not isinstance(file, dict) or file.get("type") != "file" or file.get("path") != path
            or not re.fullmatch(r"[0-9a-f]{40}", str(file.get("sha")))):
        raise ValueError(f"GitHub did not return the requested file at {sha}")
    if file.get("encoding") == "base64" and isinstance(file.get("content"), str):
        data = base64.b64decode("".join(file["content"].splitlines()), validate=True)
    else:
        data, route = github(f"{prefix}/git/blobs/{file['sha']}", "application/vnd.github.raw+json")
    if hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() != file["sha"]:
        raise ValueError(f"file bytes do not match the returned blob at {sha}")
    return data, route


def content_at(source, repo, sha, path, online):
    if repo is not None:
        try:
            return git_file(repo, sha, path), "git-object"
        except (OSError, subprocess.SubprocessError):
            pass
    if not online:
        raise ValueError("offline read requires the selected Git object or a receipt-checked file")
    repository = github_repo(source)
    if repository:
        try:
            return github_file(repository, sha, path)
        except (OSError, HTTPException):
            pass
    # Hosts without a file-by-commit API can still serve an immutable Git fetch.
    with tempfile.TemporaryDirectory() as tmp:
        object_format = "sha256" if len(sha) == 64 else "sha1"
        command("git", "init", "--bare", "-q", f"--object-format={object_format}", tmp)
        command("git", "-C", tmp, "fetch", "-q", "--no-tags", "--depth=1", "--", source, sha)
        return git_file(tmp, sha, path), "git-fetch"


def content_from_ref(source, repo, ref, path, observed):
    """Select the live ref itself, never the commit observed by an earlier lookup."""
    if repo is not None:
        try:
            local = command("git", "-C", str(repo), "rev-parse", "--verify",
                            ref + "^{commit}").decode().strip()
            if local == observed:
                data = git_file(repo, ref + "^{commit}", path)
                after = command("git", "-C", str(repo), "rev-parse", "--verify",
                                ref + "^{commit}").decode().strip()
                return data, "git-ref", after
        except (OSError, subprocess.SubprocessError):
            pass
    repository = github_repo(source)
    if repository:
        try:
            data, origin = github_file(repository, ref, path)
            return data, origin, None
        except (OSError, HTTPException):
            pass
    with tempfile.TemporaryDirectory() as tmp:
        object_format = "sha256" if len(observed) == 64 else "sha1"
        command("git", "init", "--bare", "-q", f"--object-format={object_format}", tmp)
        command("git", "-C", tmp, "fetch", "-q", "--no-tags", "--depth=1", "--", source, ref)
        fetched = command("git", "-C", tmp, "rev-parse", "FETCH_HEAD^{commit}").decode().strip()
        return git_file(tmp, "FETCH_HEAD^{commit}", path), "git-fetch-ref", fetched


def cached_content(file, receipt_file, identity):
    receipt = json.loads(receipt_file.read_bytes())
    if not isinstance(receipt, dict) or any(receipt.get(k) != v for k, v in identity.items()):
        raise ValueError("saved receipt does not identify the requested source, ref, path and revision")
    data = file.read_bytes()
    if hashlib.sha256(data).hexdigest() != receipt.get("sha256"):
        raise ValueError("cached file differs from the digest in its saved receipt")
    return data, "receipt-checked-file"


def read(args):
    try:
        current, route = live_ref(args.source, args.ref)
    except (OSError, HTTPException) as exc:
        if not (args.revision or args.offline_known):
            raise ValueError("cannot read the current branch through available routes") from exc
        current, route = None, "unavailable"
    if args.connector_head and args.connector_head != current:
        raise ValueError("connector observation does not match the live branch")
    if current is not None and args.revision is None:
        for _ in range(3):
            try:
                data, origin, fetched = content_from_ref(args.source, args.repo, args.ref, args.path, current)
            except (OSError, HTTPException, ValueError, subprocess.SubprocessError):
                after, route = live_ref(args.source, args.ref)
                if after == current:
                    raise
            else:
                after, route = live_ref(args.source, args.ref)
                if after == current and (fetched is None or fetched == after):
                    break
            current = after
        else:
            raise ValueError("branch kept changing during the read; no current document returned")
        sha = current
    else:
        sha = args.revision or args.offline_known
        identity = {"repository": args.source, "ref": args.ref, "path": args.path, "revision": sha}
        if current is None and args.cached_file is not None:
            data, origin = cached_content(args.cached_file, args.receipt, identity)
        else:
            data, origin = content_at(args.source, args.repo, sha, args.path, current is not None)
    identity = {"repository": args.source, "ref": args.ref, "path": args.path, "revision": sha}
    data.decode("utf-8")
    freshness = "unverified"
    if current is not None:
        freshness = "live" if sha == current else "historical"
    receipt = {**identity, "selection": "explicit" if args.revision else "ref" if current else "offline-known",
               "observed_revision": current, "ref_source": route,
               "freshness": freshness,
               "source": origin, "sha256": hashlib.sha256(data).hexdigest()}
    return data, receipt


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=repository_path, help="repository-relative UTF-8 file")
    parser.add_argument("--source", required=True, type=source_url, help="authoritative Git repository")
    parser.add_argument("--ref", default=ref_name("main"), type=ref_name, help="current branch (default: main)")
    parser.add_argument("--repo", type=Path, help="optional local Git object store")
    parser.add_argument("--revision", type=revision, help="only for explicitly requested historical reads")
    parser.add_argument("--offline-known", type=revision, help="only for explicitly requested offline historical reads")
    parser.add_argument("--connector-head", type=revision, help="optional observation to check against the live branch")
    parser.add_argument("--cached-file", type=Path, help="offline file from a prior trusted read")
    parser.add_argument("--receipt", type=Path, help="JSON receipt for the offline --cached-file")
    args = parser.parse_args(argv)
    if (args.cached_file is None) != (args.receipt is None):
        parser.error("--cached-file and --receipt must be supplied together")
    try:
        data, receipt = read(args)
        sys.stdout.buffer.write(data)
        sys.stdout.buffer.flush()
        print(json.dumps(receipt), file=sys.stderr)
    except (OSError, HTTPException, ValueError, KeyError, subprocess.SubprocessError) as exc:
        print(f"read_skill: {args.path}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
