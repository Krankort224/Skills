"""Adapt the versioned envelope of recorded LF fixture evidence for replay."""
import hashlib


def sha256(body):
    return hashlib.sha256(body).hexdigest()


def replay_fragment(fragment, ranges, profile):
    if fragment["schema"] == profile["fragment_schema"]:
        return fragment
    # The v1 fixture identities apply under the v2 LF text contract only
    # after proving each receipt still names the same source bytes and range.
    assert fragment["schema"] == "context-semantic-v1", fragment["schema"]
    keys = ("source_file", "start", "end", "sha256")
    expected = {tuple(item[key] for key in keys) for item in ranges}
    assert all(tuple(item[key] for key in keys) in expected for item in fragment["receipts"]), fragment["shard_id"]
    return {**fragment, "schema": profile["fragment_schema"], "text_identity": profile["text_identity"]}


def replay_trial(recorded, files, profile, structural):
    plan = recorded["plan"]
    sources = {path: text.encode("utf-8") for path, text in files.items()}
    assert set(sources) == set(plan["sources"])
    assert all(b"\r" not in body and b"\0" not in body for body in sources.values())
    lines = {path: body.splitlines(keepends=True) for path, body in sources.items()}
    assert plan["sources"] == {path: {"sha256": sha256(body), "line_count": len(lines[path])}
                               for path, body in sources.items()}
    shards = {shard["id"]: shard["ranges"] for shard in plan["shards"]}
    for ranges in shards.values():
        for item in ranges:
            assert item["sha256"] == sha256(b"".join(lines[item["source_file"]][item["start"] - 1:item["end"]])), item
    assert plan["schema"] == plan["prompt_version"] == "context-semantic-v1"
    upgraded = {**plan, "schema": profile["fragment_schema"], "prompt_version": profile["prompt_schema"],
                "text_identity": profile["text_identity"], "expected_profile": profile,
                "structural_sha256": sha256(structural.read_bytes().replace(b"\r\n", b"\n"))}
    return upgraded, [replay_fragment(fragment, shards[fragment["shard_id"]], profile)
                      for fragment in recorded["fragments"]]
