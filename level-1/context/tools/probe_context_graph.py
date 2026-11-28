"""Run local CLI regression cases with the pinned runtime and recorded maintenance fixture."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import probe_graphify_maintenance as fixture


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    tools = Path(__file__).resolve().parent
    case = json.loads((tools / "graphify-maintenance-cases.json").read_text(encoding="utf-8"))["cases"]["baseline"]
    checks = []
    with tempfile.TemporaryDirectory(prefix="project-graph-cli-") as directory:
        work = Path(directory)
        root, policy = work / "project", work / "policy.json"
        fixture.init_repo(root, case["files"])
        stage, _, plan, fragments = fixture.build(root, case, work / "build")
        trio = root / fixture.TARGET
        selection = {key: case[key] for key in ("scope", "exclusions", "authority_sources")}
        fixture.dump(policy, selection)

        def check(label, expected, *options, command="status", recorded=False, unresolved=False):
            args = [sys.executable, "-B", str(tools / "context_graph.py"), command,
                    "--root", str(root), "--trio", str(trio)]
            args.extend(["--use-recorded-policy"] if recorded else ["--policy", str(policy)])
            captured = subprocess.run(args + list(options), capture_output=True, text=True, encoding="utf-8",
                                      timeout=60, env=fixture.clean_env())
            assert captured.returncode == int(expected != "current" or unresolved), (label, captured)
            result = json.loads(captured.stdout)
            assert result["status"] == expected, (label, result)
            checks.append(label)
            return result

        check("placeholder-only", "missing")
        for name in fixture.NAMES:
            shutil.copyfile(stage / name, trio / name)
        def refresh(label, previous, external, expected, *options):
            args = [sys.executable, "-B", str(tools / "refresh_context_graph.py"), "--root", str(root),
                    "--trio", str(previous), "--stage", str(external), "--policy", str(policy), *map(str, options)]
            captured = subprocess.run(args, capture_output=True, text=True, encoding="utf-8",
                                      timeout=60, env=fixture.clean_env())
            result = json.loads(captured.stdout)
            assert result["status"] == expected, (label, result, captured.stderr)
            assert captured.returncode == {"current": 0, "blocked": 1}.get(expected, 2), (label, captured)
            checks.append(label)
            return result

        external = work / "work"
        captured_source = fixture.d.snapshot(root)
        assert refresh("refresh-noop", trio, external, "current")["assessment"] == "noop"
        assert not external.exists()
        absent = work / "absent"
        refresh("refuse-in-project-stage", absent, root / "stage", "blocked")
        # Exercise a custom artifact exclusion through both native recipes.
        fixture.dump(policy, {**selection, "derived_paths": [fixture.TARGET, "graphify-out", "custom/render"]})
        reading = refresh("fresh-structural-stage", absent, external, "awaiting_semantics")
        planning = work / "new-plan.json"
        fixture.dump(planning, {**plan, "structural_sha256": fixture.sha(Path(reading["structural"]))})
        complete = ["--plan", planning]
        for path in fragments:
            complete.extend(("--fragment", path))
        prepared = refresh("complete-fragments-to-members", absent, external, "awaiting_interpretation", *complete)
        members = json.loads(Path(prepared["members"]).read_text(encoding="utf-8"))
        labels = work / "community-labels.json"
        fixture.dump(labels, fixture.bind_labels(members, case["community_interpretation"]))
        wrong_labels = work / "wrong-labels.json"
        fixture.dump(wrong_labels, {**fixture.bind_labels(members, case["community_interpretation"]),
                                    "evidence_identity": "wrong"})
        refresh("reject-unbound-interpretation", absent, external, "blocked", *complete, "--labels", wrong_labels)
        finished = refresh("sealed-local-trio", absent, external, "current", *complete, "--labels", labels)
        assert fixture.v.validate_trio(Path(finished["trio"]), root=root, require_current=True)["generation_identity"] == finished["generation"]
        assert refresh("refreshed-trio-noop", finished["trio"], work / "unused", "current")["assessment"] == "noop"
        fixture.dump(policy, selection)
        assert fixture.d.snapshot(root) == captured_source

        before = fixture.d.snapshot(root)
        current = check("raw-policy-noop", "current", "--need", "src/guard.py")
        assert current["assessment"] == "noop" and current["coverage"]["status"] == "covered"
        result = check("verified-recorded-policy", "current", "--need", "external/limit.md", recorded=True)
        assert result["generation"] == current["generation"] and result["coverage"]["status"] == "outside"
        query = check("directed-neighbors", "current", "--seed", "docs_policy_grant_window", "--limit", "1",
                      command="query")["query"]
        assert query["source_file"] == "docs/policy.md" and query["source_location"] == "L2-L4", query
        assert len(query["relations"]["items"]) == 1 and query["relations"]["omitted"] > 0, query
        assert " at=" in query["relations"]["items"][0], query
        no_hit = check("unresolved-seed", "current", "--seed", "NoSuchEntity", command="query", unresolved=True)
        assert no_hit["query"]["status"] == "unresolved"
        assert fixture.d.snapshot(root) == before, "Read command changed target files"

        fixture.git(root, "commit", "-q", "--allow-empty", "-m", "Unrelated HEAD")
        assert check("unrelated-commit", "current")["generation"] == current["generation"]
        source = root / "src/guard.py"
        prior = source.read_bytes()
        source.write_bytes(prior.replace(b"24", b"48"))
        stale = check("dirty-source", "stale", "--seed", "docs_policy_grant_window", command="query")
        assert "query" not in stale
        stale_build = refresh("stale-to-structural", trio, work / "stale-build", "awaiting_semantics")
        assert stale_build["previous"] == "stale"
        source.write_bytes(prior)
        fixture.dump(policy, {**selection, "scope": "Different selection scope"})
        assert check("changed-policy", "stale")["assessment"] == "reextract_all"
        fixture.dump(policy, selection)
        old, new = root / "docs/note.md", root / "docs/new.md"
        new.write_bytes(b"# New source\n")
        assert check("new-source", "stale")["assessment"] == "reextract_all"
        new.unlink()
        old_hash = fixture.sha(old)
        old.rename(new)
        result = check("unconfirmed-removal", "blocked")
        assert result["unconfirmed_removals"]["items"] == ["docs/note.md"]
        fixture.dump(policy, {**selection, "confirmed_removals": {"docs/note.md": {
            "kind": "coordinator", "previous_sha256": old_hash, "evidence": "Observed this fixture rename"}}})
        assert check("confirmed-rename", "stale")["assessment"] == "reextract_all"

        report = trio / "GRAPH_REPORT.md"
        report.write_bytes(report.read_bytes() + b"changed")
        check("sibling-corruption", "invalid")
        report.unlink()
        check("partial-trio", "invalid")
    print(json.dumps({"passed": len(checks), "cases": checks}))


if __name__ == "__main__":
    main()
