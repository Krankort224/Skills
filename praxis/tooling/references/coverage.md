# From a request to evidence

Map each operation to a repeatable check. Tests with descriptive names can carry this mapping. A table is useful when several interfaces or effects share an executor. Do not create an administrative project to track a small integration.

## Before building

For each step in the intended sequence record the user-visible effect, native mechanism and host prerequisites, selected interface, specimen input and a discriminating check. Include forbidden effects. Inventory related features only as far as the job requires. Separate a documented capability from an observed one.

| Example job step | Route | Required observation | Failure or boundary |
| --- | --- | --- | --- |
| Find the right sheet | Project index to list call | Stable document and sheet IDs, second page reachable | Same name in another document |
| Move a mark | Host transaction to edit call | Intended ID changes position and retains units | Stale revision leaves both sheets unchanged |
| Save and reopen | Native save to explicit destination | New session sees the changed position | No write on preview or denied operation |
| Issue a sheet | Native exporter to PDF | Old position cleared, new position visible, control unchanged | Valid stale export must fail |
| Deliver to another agent | Documented entry outside source tree | Agent locates the right version and reproduces the job | No implicit developer path or hidden credentials |

The table is a plan. Never mark a result verified because the row exists. For a missing backend report the expected host check, what remains executable and the limit on any claim.

## Choose tests by what can fail

- **Logic.** Map each public operation to the core behaviors it depends on. Isolate boundary conversion, invalid arguments, empty and ambiguous inputs, limits, order and unit conversions with known values. Check diagnostics and no change on failure.
- **Representation.** For intermediate files or messages validate format signature, structure, required fields, links, encodings, IDs and unknown content. Include an existing real-format specimen when permitted. Check a no-change round trip. A valid intermediate object cannot establish a downstream effect.
- **Backend.** Use a genuine engine on an isolated instance or approved copy. Record versions, preconditions, native success or failure, post-state and final content. Include one negative control that would fool a superficial check. Pair every export mode and claimed transformation with its own observation or label its limit.
- **Consumer.** Exercise the delivered command via a subprocess, an actual client connection or the consuming host. Check discovery, help, settings, structured results and failure codes. Use a clean working directory. For a packaged tool explicitly require the installed entry and fail if missing. A source fallback may test development only.
- **Workflow.** Combine operations as a consumer would. Verify recovery after a rejected action, restart or lost response where applicable. On changes retain old clients and add the new behavior. For a trivial operation one test may establish several layers. Record where a layer does not apply.

## Close the loop

In the task handoff, give each claim a stable operation or test name, interface and build, exact rerun command or client steps, observed result, artifact or readback locator and remaining limit. Use the project's vocabulary for passed, failed, unavailable or untested. Count actual results separately from planned checks, skipped cases and reference-only paths. Include useful failure context in the handoff, sanitizing any transcript or assertion output. Preserve a reproducible way to regenerate temporary artifacts. Never depend on a path that only existed during development.

Review from both directions. Every advertised operation needs a test or explicit gap. Every passing test must establish a named effect. A failing required check leaves the corresponding claim open. For example, a working model edit with a failed PDF check supports editing only. Resolve the failure or restrict the reported coverage. [Handoff](deployment.md) includes enough information to rerun the supported subset without the developer's session.
