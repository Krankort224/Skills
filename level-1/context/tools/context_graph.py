"""Assess and query Graphify evidence or export a separate view."""
import argparse
from contextlib import redirect_stdout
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


def coverage(needed, selected, limit, *, extraction=None, semantic=None):
    if not needed:
        return {"status": "unspecified"}
    needed = sorted(set(needed))
    outside = [name for name in needed if name not in selected]
    outcomes = [{"source_file": describe(name), "selected": name in selected,
                 "structural": extraction.get(name, {}).get("status") if extraction is not None else None,
                 "semantic_read": name in semantic if semantic is not None else None} for name in needed]
    evidence = all(item["structural"] in {"extracted", "empty"} or item["semantic_read"] for item in outcomes)
    return {"status": "outside" if outside else "covered" if evidence else "inventory-only",
            "outside": list_summary(outside, limit),
            "evidence": {"items": outcomes[:limit], "omitted": max(0, len(outcomes) - limit)}}


def read_trio(view, *, limits=None):
    if view.is_symlink() or view.is_junction():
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
        return validator.validate_trio(view, limits=limits)
    # A tracked placeholder is outside the three-artifact validator contract.
    # Copy only checked, bounded regular files into a private exact-trio view.
    with tempfile.TemporaryDirectory(prefix="context-graph-view-") as directory:
        private = Path(directory)
        for name in TRIO:
            path = view / name
            if not validator.regular(path):
                raise ValueError("Expected a regular trio artifact")
            (private / name).write_bytes(validator.read_bounded(path, 2 * validator.resolve_limits(limits)["max_artifact_bytes"]))
        return validator.validate_trio(private, limits=limits)


def current_policy(args, previous, validator):
    if args.use_recorded_policy:
        return previous
    policy = validator.strict_json(args.policy)
    if not isinstance(policy, dict) or not isinstance(policy.get("scope"), str):
        raise ValueError("Expected project policy with scope, exclusions and authority_sources")
    for key in ("exclusions", "authority_sources", "derived_paths", "semantic_exclusions"):
        if key in {"derived_paths", "semantic_exclusions"} and key not in policy:
            continue
        if not isinstance(policy.get(key), list) or any(not isinstance(path, str) for path in policy[key]):
            raise ValueError("Expected a list of strings for " + key)
    removals = policy.get("confirmed_removals", {})
    validator.resolve_limits(policy.get("limits"))
    if not isinstance(removals, dict) or any(not isinstance(entry, dict) for entry in removals.values()):
        raise ValueError("Expected confirmed_removals records keyed by previous path")
    return policy


def node_site(graph, node):
    data = graph.nodes[node]
    return {"id": describe(node), **{k: describe(data.get(k, "")) for k in
                                    ("label", "source_file", "source_location")}}


def ranked_summary(rows, limit):
    return {"items": rows[:limit], "omitted": max(0, len(rows) - limit)}


def directed_path(graph, source, target):
    import networkx as nx
    from graphify.serve import (_confidence_tag, _path_confidence_line, _path_hop_datas,
                               _path_search_graph, _weakest_shortest_path, edge_datas, edge_evidence)

    result = {"status": "not_found", "source": source, "target": target}
    if source == target:
        return {**result, "detail": "Both endpoints resolve to the same node."}
    try:
        nodes, count, capped = _weakest_shortest_path(_path_search_graph(graph, False), graph, source, target)
    except nx.NetworkXNoPath:
        return {**result, "detail": "No directed path found between the resolved endpoints."}
    hops = len(nodes) - 1
    if hops > 8:
        return {**result, "detail": f"Path exceeds max_hops=8 ({hops} hops found)."}

    # Use native traversal and evidence without re-entering label resolution.
    evidence = _path_hop_datas(graph, nodes)
    segments = [graph.nodes[source].get("label", source)]
    for u, v, data in zip(nodes, nodes[1:], evidence):
        forward = any(d.get("_src", a) == u for a, b in ((u, v), (v, u))
                      if graph.has_edge(a, b) for d in edge_datas(graph, a, b))
        relation = "/".join(sorted({d["relation"] for d in data if d.get("relation")})) or "related"
        tags = "/".join(sorted({_confidence_tag(e) for d in data for e in edge_evidence(d) if e.get("confidence")}))
        label = relation + (f" [{tags}]" if tags else "")
        segments.extend((f"--{label}-->" if forward else f"<--{label}--", graph.nodes[v].get("label", v)))
    summary = _path_confidence_line(evidence)
    if count > 1 and summary:
        summary += f" (weakest of {'256+' if capped else count} equal-length routes)"
    detail = f"Shortest path ({hops} hops):\n  " + " ".join(segments) + (f"\n{summary}" if summary else "")
    return {**result, "status": "resolved", "detail": describe(detail, 1800)}


def investigate(checked, seed, limit, target=None, *, args=None):
    from graphify.paths import load_node_link_graph
    from graphify.serve import _neighbor_lines, _resolve_single_node

    graph = load_node_link_graph(checked["graph"])
    impact = getattr(args, "impact", None)
    if args is not None and impact:
        from graphify.affected import resolve_seed_outcome
        node, rivals = resolve_seed_outcome(graph, seed, args.root.resolve())
        if node is None:
            return {"status": "unresolved", "detail": "Ambiguous impact seed" if rivals else "No impact seed match",
                    "candidates": list_summary(rivals, limit)}
    else:
        node, refusal = (seed, None) if seed in graph else _resolve_single_node(graph, seed)
        if refusal:
            return {"status": "unresolved", "detail": describe(refusal, 1500)}
    neighbors = _neighbor_lines(graph, node)
    result = {"status": "resolved", **node_site(graph, node), "relations": list_summary(neighbors, limit)}
    if args is not None and getattr(args, "question", None):
        from graphify.serve import _query_graph_text
        text = _query_graph_text(graph, args.question, seeds=[node], seed_root=args.root.resolve(),
                                 mode=args.walk or "bfs", depth=args.depth or (1 if args.structural else 2),
                                 token_budget=1200)
        result.update(context=describe(text, 6000), context_clipped=len(text) > 6000)
    if args is not None and impact:
        from graphify.affected import affected_nodes
        hits = affected_nodes(graph, node, relations=impact, depth=args.depth or 2)
        rows = [{"node_id": describe(h.node_id), "depth": h.depth, "relation": describe(h.via_relation),
                 "via_file": describe(h.via_file or ""), "via_location": describe(h.via_location or "")}
                for h in hits[:limit]]
        result["impact"] = {"items": rows, "omitted": len(hits) - len(rows)}
    if target is None:
        return result
    other, refusal = (target, None) if target in graph else _resolve_single_node(graph, target)
    if refusal:
        return result, {"status": "unresolved", "detail": describe(refusal, 1500)}
    return result, directed_path(graph, node, other)


def communities_of(graph):
    communities = {}
    for node, data in graph.nodes(data=True):
        communities.setdefault(data["community"], []).append(node)
    return communities


def community_labels(checked):
    return {int(k): value["label"] for k, value in
            checked["graph"]["graph"]["context"]["community_interpretation"].items()}


def overview(checked, args):
    import networkx as nx
    from graphify.analyze import god_nodes, surprising_connections
    from graphify.paths import load_node_link_graph

    graph = load_node_link_graph(checked["graph"])
    communities, labels = communities_of(graph), community_labels(checked)
    if args.community is not None:
        if args.community not in communities:
            raise ValueError("Unknown stored community")
        nodes = sorted(communities[args.community])
        return {"community": args.community, "label": describe(labels[args.community]),
                "members": {"items": [node_site(graph, n) for n in nodes[:args.limit]],
                            "omitted": max(0, len(nodes) - args.limit)}}
    hubs = god_nodes(graph, top_n=len(graph))
    bridges = surprising_connections(graph, communities, top_n=graph.number_of_edges())
    rows = [{"id": cid, "label": describe(labels[cid]), "members": len(communities[cid])}
            for cid in sorted(communities)]
    components = sorted(((len(group), min(group)) for group in nx.weakly_connected_components(graph)),
                        key=lambda item: (-item[0], item[1]))
    isolated = sorted(nx.isolates(graph))
    return {"hubs": {"items": [{**node_site(graph, h["id"]), "degree": h["degree"]} for h in hubs[:args.limit]],
                     "omitted": max(0, len(hubs) - args.limit)},
            "bridges": {"items": [{k: [describe(s) for s in v] if k == "source_files" else describe(v)
                                   for k, v in row.items()} for row in bridges[:args.limit]],
                        "omitted": max(0, len(bridges) - args.limit)},
            "communities": ranked_summary(rows, args.limit),
            "weak_components": {"items": [{"members": count, "sample": node_site(graph, node)}
                                           for count, node in components[:args.limit]],
                                "omitted": max(0, len(components) - args.limit)},
            "isolates": {"items": [node_site(graph, n) for n in isolated[:args.limit]],
                         "omitted": max(0, len(isolated) - args.limit)}}


def structural_query(args):
    import validate_context_fragments as validator

    root, stage = args.root.resolve(strict=True), args.structural.resolve(strict=True)
    if root.is_relative_to(stage) or stage.is_relative_to(root):
        raise ValueError("Structural query requires a separate external stage")
    receipt = stage / "structural-read.json"
    baseline = stage / "structural/artifacts/graph.json"
    for path in (receipt, baseline):
        if path.resolve(strict=True) != path or path.is_symlink():
            raise ValueError("Structural stage must contain its original real files")
    policy = current_policy(args, {}, validator)
    bounds = validator.resolve_limits(policy.get("limits"))
    data = validator.read_text_bytes(baseline, bounds["max_artifact_bytes"])
    graph = validator.strict_json_bytes(data, bounds["max_artifact_bytes"])
    recorded = validator.strict_json(receipt)
    if not isinstance(recorded, dict) or not isinstance(recorded.get("derived_paths"), list):
        raise ValueError("Invalid structural stage binding")
    for path in args.need:
        validator._relative(path)
    options = {"derived_paths": policy.get("derived_paths", recorded["derived_paths"])}
    observed = validator.snapshot(root, policy["exclusions"], policy["authority_sources"], scope=policy["scope"],
                                  semantic_exclusions=policy.get("semantic_exclusions", []), limits=policy.get("limits"), **options)
    profile = validator.profile(Path(__file__).resolve().parent)
    bindings = structural_binding(root, observed, profile, data, validator)
    c = graph["graph"]["context"]
    if (recorded != bindings or graph.get("directed") is not True or c.get("graphify_revision") != validator.REVISION
            or c.get("mode") != validator.STRUCTURAL_MODE or c.get("text_identity") != validator.CANONICAL_TEXT
            or c.get("selection_sha256") != observed["identity"] or c.get("extraction_profile_sha256") != validator._digest(profile)
            or c.get("semantic_extraction") != "not performed"
            or "maintenance" in c or c["sources"] != observed["sources"] or c["excludes"] != observed["exclusions"]
            or c["configuration_hashes"] != observed["configuration"]):
        raise ValueError("Structural evidence does not match its baseline, project policy or runtime profile")
    return {"status": "structural", "input": c["input_identity"], "structural_sha256": bindings["sha256"],
            "coverage": coverage(args.need, observed["sources"], args.limit, extraction=c["extraction_status"], semantic=()),
            "query": investigate({"graph": graph}, args.seed, args.limit, args=args)}


def structural_binding(root, snapshot, profile, data, validator):
    selected = validator.portable_snapshot(snapshot)
    return {"schema": "context-structural-binding-v3", "text_identity": validator.CANONICAL_TEXT,
            "scope_profile": validator._digest({"snapshot": selected, "profile": profile}),
            "derived_paths": snapshot["derived_paths"], "sha256": validator.sha(data)}


def external_output(path, *protected):
    tools = Path(__file__).resolve().parent
    skills = next((path for path in tools.parents if (path / ".git").exists()),
                  tools.parents[2] if tools.parent.parent.name == "level-1" else tools.parent)
    if path.is_symlink() or path.exists():
        raise ValueError("Use a fresh external output directory")
    output = path.resolve()
    for item in (*protected, skills):
        if item and (output.is_relative_to(item.resolve()) or item.resolve().is_relative_to(output)):
            raise ValueError("Export directory must be fresh and separate from source, trio, policy and tools")
    return output


def export_view(checked, args):
    from graphify.paths import load_node_link_graph

    output = external_output(args.output_dir, args.root, args.trio, args.policy)
    graph = load_node_link_graph(checked["graph"])
    communities = communities_of(graph)
    output.mkdir()
    if args.format == "graphml":
        from graphify.export import to_graphml
        path = output / "graph.graphml"
        to_graphml(graph, communities, str(path))
    elif args.format == "html":
        from graphify.exporters.html import to_html

        path = output / "graph.html"
        # Even native aggregation's recursive overlay lookup sees only this new directory.
        with redirect_stdout(sys.stderr):
            written = to_html(graph, communities, str(path), community_labels(checked),
                              node_limit=args.node_limit, learning_overlay={})
        if not written or not path.is_file() or not path.stat().st_size:
            raise ValueError("Native HTML exporter declined or did not write the requested view")
        return {"status": "exported", "format": "html", "output": str(path), "trio": False, "lossy": True,
                "aggregated": len(graph) > args.node_limit, "node_limit": args.node_limit,
                "nodes": len(graph), "edges": graph.number_of_edges()}
    elif args.format == "wiki":
        from graphify.analyze import god_nodes
        from graphify.wiki import to_wiki
        path = output / "index.md"
        articles = to_wiki(graph, communities, output, community_labels(checked), god_nodes_data=god_nodes(graph, top_n=5))
        if len(list(output.glob("*.md"))) != articles + 1 or not path.is_file():
            raise ValueError("Wiki exporter did not produce its reported article set")
    else:
        from graphify.export import to_obsidian
        path = output
        notes = to_obsidian(graph, communities, str(output), community_labels(checked))
        if notes != len(graph) + len(communities):
            raise ValueError("Obsidian exporter did not produce all node and community notes")
    return {"status": "exported", "format": args.format, "output": str(path),
            "nodes": graph.number_of_nodes(), "edges": graph.number_of_edges()}


def run(args):
    if args.command == "compose":
        from context_namespace import compose
        output = external_output(args.output_dir, args.inputs, *(record[1] for record in args.records))
        return compose(args.records, output)
    if getattr(args, "structural", None):
        return structural_query(args)
    import validate_context_fragments as validator
    explicit_policy = None if args.use_recorded_policy else current_policy(args, {}, validator)
    try:
        checked = read_trio(args.trio, limits=explicit_policy.get("limits") if explicit_policy else None)
    except (ValueError, KeyError, TypeError, IndexError, RecursionError, NotADirectoryError) as error:
        return {"status": "invalid", "detail": describe(error)}
    if checked is None:
        return {"status": "missing"}
    for path in args.need:
        validator._relative(path)
    previous = checked["snapshot"]
    policy = explicit_policy or current_policy(args, previous, validator)
    selection = validator.snapshot(
        args.root, policy["exclusions"], policy["authority_sources"],
        previous_sources=previous["sources"], scope=policy["scope"],
        derived_paths=policy.get("derived_paths", previous["derived_paths"]),
        semantic_exclusions=policy.get("semantic_exclusions", []), limits=policy.get("limits"))
    assessment = validator.assess_reuse(
        checked["graph"]["graph"]["context"]["maintenance"], selection,
        validator.profile(Path(__file__).resolve().parent),
        confirmed_removals=policy.get("confirmed_removals"))
    action = assessment["status"]
    state = {"noop": "current", "blocked": "blocked",
             "reuse_some": "stale", "reextract_all": "stale"}[action]
    if state == "current" and previous != validator.portable_snapshot(selection):
        return {"status": "invalid", "detail": "No-op assessment and complete snapshot disagree"}
    captured = checked["graph"]["graph"]["context"]
    read_sources = captured["semantic"]["sources"] if state == "current" else None
    extraction = captured["extraction_status"] if state == "current" else None
    result = {"status": state, "assessment": action, "input": checked["input_identity"],
              "generation": checked["generation_identity"], "selected_sources": len(selection["sources"]),
              "structural_sources": len(selection["structural_sources"]),
              "semantic_sources": len(selection["semantic_sources"]),
              "unsupported_native_lines": len(selection["unsupported_native_lines"]),
              "semantic_read_sources": len(read_sources) if read_sources is not None else None,
              "semantic_unread_sources": len(selection["sources"]) - len(read_sources) if read_sources is not None else None,
              "coverage": coverage(args.need, selection["sources"], args.limit, extraction=extraction, semantic=read_sources),
              "reason": [describe(reason) for reason in assessment["reasons"]],
              "unconfirmed_removals": list_summary(assessment["required_removal_confirmations"], args.limit)}
    if args.command == "query" and state == "current":
        if getattr(args, "overview", False):
            result["overview"] = overview(checked, args)
        else:
            answer = investigate(checked, args.seed, args.limit, getattr(args, "target", None), args=args)
            if isinstance(answer, tuple):
                result["query"], result["path"] = answer
            else:
                result["query"] = answer
    if args.command == "export" and state == "current":
        result["export"] = export_view(checked, args)
    return result


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    compose = commands.add_parser("compose", help="bind and compose immutable local repository graph views")
    compose.add_argument("--inputs", type=Path, required=True, help="JSON manifest of 2 to 4 immutable inputs")
    compose.add_argument("--output-dir", type=Path, required=True, help="fresh external destination directory")
    for command in ("status", "query", "export"):
        sub = commands.add_parser(command)
        sub.add_argument("--root", type=Path, required=True, help="current target project or worktree")
        view = sub.add_mutually_exclusive_group(required=True)
        view.add_argument("--trio", type=Path, help="immutable trio view or sealed local stage")
        if command == "query":
            view.add_argument("--structural", type=Path, help="external working directory from managed refresh")
        policy = sub.add_mutually_exclusive_group(required=True)
        policy.add_argument("--policy", type=Path, help="current project-owned selection policy JSON")
        policy.add_argument("--use-recorded-policy", action="store_true",
                            help="use the embedded selection rules after verifying their applicability")
        sub.add_argument("--need", action="append", default=[], metavar="PATH",
                         help="check coverage of a canonical project-relative source (repeatable)")
        sub.add_argument("--limit", type=int, default=8, metavar="N", help="display 1 to 32 items per list")
        if command == "query":
            subject = sub.add_mutually_exclusive_group(required=True)
            subject.add_argument("--seed", help="node ID, label or qualified symbol")
            subject.add_argument("--overview", action="store_true", help="rank hubs/bridges and inspect stored communities")
            mode = sub.add_mutually_exclusive_group()
            mode.add_argument("--target", help="target for a bounded directed path from the seed")
            mode.add_argument("--question", help="source question for bounded context traversal")
            mode.add_argument("--impact", action="append", metavar="RELATION", help="explicit reverse-impact relation (repeatable)")
            sub.add_argument("--community", type=int, help="inspect members of one stored community")
            sub.add_argument("--walk", choices=("bfs", "dfs"))
            sub.add_argument("--depth", type=int, choices=range(1, 9))
        if command == "export":
            sub.add_argument("--format", choices=("graphml", "wiki", "obsidian", "html"), required=True)
            sub.add_argument("--node-limit", type=int, help="positive HTML aggregation threshold")
            sub.add_argument("--output-dir", type=Path, required=True, help="fresh external destination directory")
    args = parser.parse_args(argv)
    if args.command == "compose":
        from context_namespace import inputs
        try:
            args.records = inputs(args.inputs)
        except (OSError, ValueError, RecursionError) as error:
            parser.error(describe(error))
        return args
    if not 1 <= args.limit <= 32:
        parser.error("--limit must be between 1 and 32")
    if args.command == "export" and ((args.format == "html" and (args.node_limit or 0) < 1)
                                     or (args.format != "html" and args.node_limit is not None)):
        parser.error("HTML requires a positive --node-limit; not valid for other formats")
    if args.command == "query":
        if (args.overview and (args.target or args.question or args.impact)
                or args.community is not None and not args.overview
                or args.walk and not args.question or args.depth and not (args.question or args.impact)):
            parser.error("Use --walk with --question, --depth with --question or --impact, and --community with --overview")
        if args.structural and (not args.seed or not args.question or not args.policy):
            parser.error("Structural queries require --seed, --question and current --policy")
        if args.impact and (len(args.impact) > 32 or any(not r.strip() or len(r) > 120 for r in args.impact)):
            parser.error("Provide 1 to 32 nonempty relation names of at most 120 characters")
        if args.question is not None and (not args.question.strip() or len(args.question) > 1200):
            parser.error("Question must have 1 to 1200 characters")
    return args


def main():
    args = parse_args()
    result: dict
    try:
        result = run(args)
    except (ImportError, OSError, ValueError, KeyError, TypeError, RecursionError, RuntimeError) as error:
        result = {"status": "blocked", "detail": describe(error)}
    print(json.dumps(result, ensure_ascii=False, allow_nan=False))
    return 0 if (result["status"] in ("current", "structural", "composed")
                 and all(result[key]["status"] == "resolved" for key in ("query", "path") if key in result)) else 1


if __name__ == "__main__":
    raise SystemExit(main())
