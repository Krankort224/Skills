# Tool contracts

Resolve tools from the activated skill directory or a system installation with the same interface and checks. A system tool may have another name. Inspect its callable schema, inputs and outputs before substituting it. Both bundled commands use Python 3 and the standard library. The working directory may be any project.

## Locate and read the skill

A standing instruction can say: “At the start of every turn, act as arbiter. Read arbitration and its required resources from current Skills `main`.” Configure the source URL and repository-relative entry path with the instruction or installation. Keep the skill source distinct from the project being worked on.

1. Prefer an available system reader that reads the current branch. Otherwise use a verified bundled reader or an authorized connector's file read with `ref=main`. This first read works without an installed executable. A preloaded entry can locate the package, but cannot establish currentness.
2. Read required resources from `main` when needed. Recheck before a new task or required turn-start read; reload affected entries and resources when the branch advances during related reads. Retain separate result pins belonging to the task. A skill refresh never rebases subject artifacts.
3. Before running a bundled script, verify its installed bytes against current `main` or execute from a checkout refreshed from that branch. On a flattened installation obtain the complete skill directory, preserving internal paths. Verify access to the selected operation and both scripts. An incomplete or stale installation remains a specific access/freshness gap.

Example from any working directory, with installer-supplied values:

```sh
python3 "$SKILL_DIR/scripts/read_skill.py" --source "$SKILL_SOURCE" --ref main "$SKILL_ENTRY"
```

The reader returns the exact UTF-8 document on stdout and a JSON receipt on stderr. Check the exit code. Ordinary reads select the branch itself and check it before and after reading, retrying a changed read. Receipt commits and digests describe evidence only. An optional `--repo <checkout>` supplies a local branch when it matches the live source. A connector-only host reads the file with `ref=main`; a saved `--connector-head` observation never replaces a live branch read.

If current `main` is unavailable through permitted routes, report the blocked read and continue independent work. The reader retains `--revision <commit>` and `--offline-known <commit>` for explicitly requested historical/offline work only. A checked old object or `--cached-file <document> --receipt <receipt.json>` can establish historical integrity; it cannot satisfy a current-main requirement.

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
