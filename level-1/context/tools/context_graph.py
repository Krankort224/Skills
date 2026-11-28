"""Assess or query a project-owned mixed Graphify generation without writing to it."""
import argparse
import json
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True

TRIO = {"graph.json", "graph.html", "GRAPH_REPORT.md"}


def describe(text, limit=600):
    text = str(text)
    return text if len(text) <= limit else text[:limit] + "… [truncated]"


def list_summary(values, limit):
    return {"items": [describe(item) for item in values[:limit]], "omitted": max(0, len(values) - limit)}


def coverage(needed, selected, limit):
    if not needed:
        return {"status": "unspecified"}
    missing = sorted(set(needed) - selected.keys())
    return {"status": "outside" if missing else "covered", "outside": list_summary(missing, limit)}


def read_trio(view):
    if view.is_symlink():
        raise ValueError("Symlinked trio directory")
    try:
        names = {path.name for path in view.iterdir()}
    except FileNotFoundError:
        return None
    if not names - {".gitkeep"}:
        return None
    if names - {".gitkeep"} != TRIO:
        raise ValueError("Incomplete or unexpected contents in trio view")
    import validate_context_fragments as validator
    if names == TRIO:
        return validator.validate_trio(view)
    # A tracked placeholder is outside the three-artifact validator contract.
    # Copy only checked, bounded regular files into a private exact-trio view.
    with tempfile.TemporaryDirectory(prefix="context-graph-view-") as directory:
        private = Path(directory)
        for name in TRIO:
            path = view / name
            if path.is_symlink():
                raise ValueError("Symlinked trio artifact")
            (private / name).write_bytes(validator.read_bounded(path))
        return validator.validate_trio(private)


def current_policy(args, previous, validator):
    if args.use_recorded_policy:
        return previous
    policy = validator.strict_json(args.policy)
    if not isinstance(policy, dict) or not isinstance(policy.get("scope"), str):
        raise ValueError("Expected project policy with scope, exclusions and authority_sources")
    for key in ("exclusions", "authority_sources", "derived_paths"):
        if key == "derived_paths" and key not in policy:
            continue
        if not isinstance(policy.get(key), list) or any(not isinstance(path, str) for path in policy[key]):
            raise ValueError("Expected a list of strings for " + key)
    removals = policy.get("confirmed_removals", {})
    if not isinstance(removals, dict) or any(not isinstance(entry, dict) for entry in removals.values()):
        raise ValueError("Expected confirmed_removals records keyed by previous path")
    return policy


def investigate(checked, seed, limit):
    from graphify.paths import load_node_link_graph
    from graphify.serve import _neighbor_lines, _resolve_single_node

    graph = load_node_link_graph(checked["graph"])
    node, refusal = (seed, None) if seed in graph else _resolve_single_node(graph, seed)
    if refusal:
        return {"status": "unresolved", "detail": describe(refusal, 1500)}
    data = graph.nodes[node]
    neighbors = _neighbor_lines(graph, node)
    relations = list_summary(neighbors, limit)
    return {"status": "resolved", "id": describe(node), "label": describe(data.get("label", "")),
            "source_file": describe(data.get("source_file", "")),
            "source_location": describe(data.get("source_location", "")), "relations": relations}


def run(args):
    try:
        checked = read_trio(args.trio)
    except (ValueError, KeyError, TypeError, IndexError, RecursionError, NotADirectoryError) as error:
        return {"status": "invalid", "detail": describe(error)}
    if checked is None:
        return {"status": "missing"}
    import validate_context_fragments as validator

    for path in args.need:
        validator._relative(path)
    previous = checked["snapshot"]
    policy = current_policy(args, previous, validator)
    selection = validator.snapshot(
        args.root, policy["exclusions"], policy["authority_sources"],
        previous_sources=previous["sources"], scope=policy["scope"],
        derived_paths=policy.get("derived_paths", previous["derived_paths"]))
    assessment = validator.assess_reuse(
        checked["graph"]["graph"]["context"]["maintenance"], selection,
        validator.profile(Path(__file__).resolve().parent),
        confirmed_removals=policy.get("confirmed_removals"))
    action = assessment["status"]
    state = {"noop": "current", "blocked": "blocked",
             "reuse_some": "stale", "reextract_all": "stale"}[action]
    if state == "current" and previous != {k: v for k, v in selection.items() if k != "previous_status"}:
        return {"status": "invalid", "detail": "No-op assessment and complete snapshot disagree"}
    result = {"status": state, "assessment": action, "input": checked["input_identity"],
              "generation": checked["generation_identity"], "selected_sources": len(selection["sources"]),
              "coverage": coverage(args.need, selection["sources"], args.limit),
              "reason": [describe(reason) for reason in assessment["reasons"]],
              "unconfirmed_removals": list_summary(assessment["required_removal_confirmations"], args.limit)}
    if args.command == "query" and state == "current":
        result["query"] = investigate(checked, args.seed, args.limit)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("status", "query"):
        sub = commands.add_parser(command)
        sub.add_argument("--root", type=Path, required=True, help="current target project or worktree")
        sub.add_argument("--trio", type=Path, required=True, help="immutable trio view or sealed local stage")
        policy = sub.add_mutually_exclusive_group(required=True)
        policy.add_argument("--policy", type=Path, help="current project-owned selection policy JSON")
        policy.add_argument("--use-recorded-policy", action="store_true",
                            help="use the embedded selection rules after verifying their applicability")
        sub.add_argument("--need", action="append", default=[], metavar="PATH",
                         help="check coverage of a canonical project-relative source (repeatable)")
        sub.add_argument("--limit", type=int, default=8, metavar="N", help="display 1 to 32 items per list")
        if command == "query":
            sub.add_argument("--seed", required=True, help="node ID, label or qualified symbol")
    args = parser.parse_args()
    if not 1 <= args.limit <= 32:
        parser.error("--limit must be between 1 and 32")
    try:
        result = run(args)
    except (ImportError, OSError, ValueError, KeyError, TypeError, RecursionError, RuntimeError) as error:
        result = {"status": "blocked", "detail": describe(error)}
    print(json.dumps(result, ensure_ascii=False, allow_nan=False))
    return 0 if result["status"] == "current" and result.get("query", {}).get("status") != "unresolved" else 1


if __name__ == "__main__":
    raise SystemExit(main())
