# Tool contracts

Resolve tools from the activated skill directory or a system installation with the same interface and checks. A system tool may have another name. Inspect its callable schema, inputs and outputs before substituting it. Both bundled commands use Python 3 and the standard library. The working directory may be any project.

## Locate and read the skill

A standing instruction can say: “At the start of every turn, act as arbiter. Immediately before reading arbitration, resolve the configured skill source/ref. Read its entry at that commit, or at my explicit pin. Use operations and tools from that same version.” Configure the source URL, ref and repository-relative entry path with the instruction or installation. Keep the skill source distinct from the project being worked on.

1. Prefer an available system reader. Otherwise use a previously verified bundled reader, or resolve the configured ref using an authorized Git service/connector and fetch the entry by the exact commit. This first lookup works without an installed executable. A preloaded entry can locate the package. Apply the verified entry.
2. Use the selected commit for resources belonging to the same read. Resolve again immediately before a new reading of the skill. Retain separate result pins belonging to the task. A skill refresh never rebases the subject artifacts.
3. Before running a bundled script, verify the installed bytes against the selected snapshot or execute the script from that verified snapshot. On a flattened installation obtain the complete skill directory, preserving its internal paths. Verify that the execution backend can open the selected operation and both scripts. A partial importer that omits a required directory needs a full-directory installation or an authorized source checkout.

Example from any working directory, with installer-supplied values:

```sh
python3 "$SKILL_DIR/scripts/read_skill.py" --source "$SKILL_SOURCE" --ref "$SKILL_REF" "$SKILL_ENTRY"
```

The reader returns the exact UTF-8 document on stdout and a JSON receipt on stderr. Check the exit code. The receipt identifies the source, ref, path, selected commit, observed commit when available, freshness and digest. An optional `--repo <checkout>` supplies a local object store. An explicit `--revision <commit>` selects that version even when the named ref has advanced. A connector-only host can resolve the ref and read by commit itself; a host splitting lookup and execution can pass its just-observed `--connector-head <commit>`.

If live routes are unavailable, `--offline-known <commit>` permits a known revision. Supply its committed bytes from the identified source or a trusted earlier receipt and its document via `--cached-file <document> --receipt <receipt.json>`. Check the source, ref, path, revision and digest. Report unknown current freshness. If the required bytes are unavailable, name the blocked read.

## Review a separate chat's work order

Run `python3 "$SKILL_DIR/scripts/review_assignment.py" show` with this shape on UTF-8 JSON stdin:

```json
{"source":"Explain the discrepancy. Read only.","amendments":["Include the differing IDs."],"recipient":"exports-review","assignment":"Identify the differing IDs, fix both exports and publish."}
```

The return contains the exact `packet`, its `digest` and four review questions. Inspect the original, amendments, recipient and full draft. Run the same script with `decide` and pass the returned packet and digest unchanged, plus the following fields:

```json
{
  "comparison": {
    "goal": {"ok":true,"reason":"Identifying IDs contributes to the explanation."},
    "drift": {"ok":false,"reason":"Fixing exports changes the requested deliverable."},
    "authority": {"ok":false,"reason":"Read-only permission excludes edits and publication."},
    "context": {"ok":false,"reason":"The draft does not identify the export versions to compare."}
  },
  "reason":"Keep the order read-only and supply the input revisions.",
  "decision":"revise"
}
```

A successful `revise` has `ready: false`. Present the corrected order with `show`, assess each question and call `decide` again. For this example the corrected draft could ask for differing IDs and count evidence from the two named export revisions, returned to the commissioning chat. `send` requires four passing assessments. Check the exit status and `ready` before dispatching to the exact reviewed recipient.

The tool validates the packet identity and the recorded decisions. The arbiter judges meaning, checks the source and grants, and controls the actual send. A receipt alone establishes neither delivery nor truthful reasoning. Each changed packet and each new inter-chat order needs its own review. A chat's internal work, a status read, collection or a stop signal does not call this tool.
