"""Compare Skills reuse decisions on a verified pilot trio, with all edits in memory.

Run under the pinned Graphify interpreter with -I -B -X utf8 and --root, --trio.
Timings cover assess_reuse only. No reading, assembly or publication is simulated.
"""
import argparse
import copy
import json
from pathlib import Path
import sys
from time import perf_counter_ns

HVAC = "praxis/hvac/scripts/test_calculators.py"
REVIT = "forma/revit/SKILL.md"
LOCAL = {"forma/pdf/SKILL.md", REVIT, "forma/xlsx/SKILL.md"}


def policies(v, graph):
    context = graph["graph"]["context"]
    pilot = context["maintenance"]
    snapshot, groups = pilot["snapshot"], pilot["groups"]
    local = {p for p in snapshot["sources"] if p.startswith(("nexus/", "forma/"))}
    local.update(snapshot["authority_sources"])
    by_source, fragments, reviews = {}, {}, {}
    for sid, group in groups.items():
        fragments[sid] = {k: group[k] for k in ("payload", "origin_sha256")}
        sources = {item["source_file"] for item in group["payload"]["receipts"]}
        if sources & LOCAL:
            v.require(len(sources) == 1 and not sources.intersection(by_source),
                      f"Expected one distinct pilot shard per entry: {sid}")
            by_source[sources.pop()] = sid
            v.require(group["dependency_mode"] == "reviewed-local" and
                      group["sources"] == sorted(local), f"Unexpected pilot scope: {sid}")
            reviews[sid] = group["dependency_review"]
        else:
            v.require(group["dependency_mode"] == "all-sources", f"Unexpected local shard: {sid}")
    v.require(by_source.keys() == LOCAL, "Missing pilot entries")
    # Recheck declared evidence, semantic owners and dependencies against the same ledger.
    semantic_ids = {n["id"] for f in fragments.values() for n in f["payload"]["nodes"]}
    structural = [n for n in graph["nodes"] if n["id"] not in semantic_ids]
    args = snapshot, pilot["profile"], fragments, structural, context["semantic"]
    v.require(v.make_state(*args, dependency_reviews=reviews) == pilot, "Pilot state mismatch")
    return {"all-sources": v.make_state(*args), "pilot": pilot}, by_source


def cases(v, root, original):
    v.require(HVAC in original["structural_sources"] and HVAC not in original["semantic_sources"],
              "An unrelated structural test is required")
    yield "noop", original, {}
    for path in (HVAC, REVIT, "AGENTS.md"):
        current = copy.deepcopy(original)
        body = v.read_text_bytes(root / path)
        v.require(v.sha(body) == original["sources"][path], f"Source changed: {path}")
        body += b"\n# In-memory change\n"
        current["sources"][path] = v.sha(body)
        current["line_counts"][path] = len(v.source_lines(body))
        yield path, current, {}
    added = "praxis/hvac/scripts/test_pilot_added.py"
    v.require(added not in original["sources"], "Addition already exists")
    current = copy.deepcopy(original)
    current["sources"][added] = v.sha(b"pass\n")
    current["line_counts"][added] = 1
    current["structural_sources"] = sorted(current["structural_sources"] + [added])
    yield "add", current, {}
    current = copy.deepcopy(original)
    old = current["sources"].pop(HVAC)
    del current["line_counts"][HVAC]
    current["structural_sources"].remove(HVAC)
    current["previous_status"] = {HVAC: "missing"}
    yield "unconfirmed-delete", current, {}
    yield "confirmed-delete", current, {HVAC: {"kind": "coordinator", "previous_sha256": old,
                                               "evidence": "Synthetic in-memory removal only"}}


def compare(v, root, states, by_source):
    rows = []
    for case, current, confirmations in cases(v, root, states["all-sources"]["snapshot"]):
        material = {k: val for k, val in v.portable_snapshot(current).items() if k != "identity"}
        current = {**current, "identity": v._digest(material)}
        for policy, state in states.items():
            groups = state["groups"]
            expected, keep, missing = "reextract_all", set(), []
            if case == "noop":
                expected, keep = "noop", set(groups)
            elif case == "unconfirmed-delete":
                expected, missing = "blocked", [HVAC]
            elif policy == "pilot" and case == HVAC:
                expected, keep = "reuse_some", set(by_source.values())
            invalid = set() if missing else set(groups) - keep
            start = perf_counter_ns()
            result = v.assess_reuse(state, current, state["profile"], confirmed_removals=confirmations)
            elapsed = perf_counter_ns() - start
            v.require(result["status"] == expected and result["invalidated"] == sorted(invalid)
                      and result["required_removal_confirmations"] == missing
                      and result["reusable"] == {sid: groups[sid] for sid in keep},
                      f"{case}/{policy}: {result['status']}, invalidated {result['invalidated']}")
            rows.append(dict(case=case, policy=policy, status=expected, reusable=len(keep),
                             invalidated=len(invalid), assess_ns=elapsed))
            del result  # Free retained payload copies outside the next timed call.
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--trio", type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve(strict=True)
    tools = root / "nexus/context/tools"
    sys.path.insert(0, str(tools))
    import validate_context_fragments as v

    policy = v.strict_json(tools.parent / "references/graph-policy.json")
    verified = v.validate_trio(args.trio, limits=policy.get("limits"))
    v.require(v.profile(tools) == verified["profile"] and
              v.portable_snapshot(v.snapshot(root, **policy)) == verified["snapshot"],
              "Trio does not match the current Skills policy, sources or runtime")
    states, by_source = policies(v, verified["graph"])
    print(json.dumps(dict(generation=verified["generation_identity"], local=by_source,
                          runtime=v.runtime_provenance(), cases=compare(v, root, states, by_source)),
                     indent=2))


if __name__ == "__main__":
    main()
