# Interface contract

Design for an agent that sees a short name, description and schema before its first call. Name actions by effect. Explain how to find valid IDs, what changes, where results appear and which errors permit another call.

1. Start with a realistic consumer sequence such as list documents, inspect one by ID, export a chosen subset, verify the result. Supply a stable identifier at each transition. Include units and reference frames in names or a documented schema. Define defaults and distinguish omitted fields from explicit null or zero.
2. Validate types, ranges, allowed enums, target and path scope at the boundary. Carry version and preconditions into mutable operations. Reject surplus options where ignoring them would change meaning. Keep independent reads separate from consequential edits.
3. Return the requested content or a bounded summary with artifact references. Declare identity, counts, warnings, partial failures and persistence stage when relevant. Document sort order, page bound, token lifetime and behavior on changed data. Keep large binary artifacts out of the conversation.
4. Use stable machine-readable failures. Distinguish invalid input, missing capabilities, denied access, conflicts, timeouts and unknown outcomes. Provide a useful recovery action without secrets, stack traces or private payloads. Preserve domain errors through each interface.
5. Prefer compatible additions. Treat changed units, defaults, effect semantics or identities as breaking. Test at least one old caller against the new behavior.

Example: a command that exports selected views accepts document and view IDs and a destination under the allowed root. Return per-view results and the actual output locations. If one view fails, identify it and preserve already committed output so recovery targets that view alone.
