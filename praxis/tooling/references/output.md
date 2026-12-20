# Check effects in the delivered output

Use for export, format conversion, rendering, media processing and other workflows where a valid project can produce the wrong result. Preserve fidelity to the selected target. Direct data inspection may be sufficient for a nonvisual operation.

## Map the pipeline

1. Separate the source, working model, serialized intermediate, recomputed native state, rendered result and delivered artifact. Identify the responsible engine and whether each stage is observable. Bind the input revision and the chosen export recipe, including units, scale, view, layers, fonts, locale and time range as applicable.
2. For each effect in the [operation map](coverage.md) identify its storage representation and its actual implementation in the consumer. Classify native, translated with known limits, project-only or unsupported. Make loss explicit before issuing output. An export omitting a required effect fails the task even when its format is valid.
3. Prefer the program's native recompute and export. If using another engine, establish equivalence for the required subset with differential samples. When only a host script can perform the operation, supply it within scope and mark real execution pending until observed. Never present a substitute rendition as native evidence.
4. For a translation record input and output ranges, conversion, clamping, precision and order. Check non-commuting transforms, repeated effects, per-layer masks, paired streams and dependency ordering. Combine duplicate stages only when equivalent. For example, a scale followed by a translation changes placement differently from translating first.
5. Use native integer indices or rational time bases when units accumulate. For 30000/1001 frames per second, convert absolute timestamps using the exact fraction and a declared rounding convention. Define inclusive and exclusive endpoints. Test a late position, transitions and a reverse conversion. Justify tolerance from sampling precision or engineering requirements, never from the error observed.

## Verify an effect independently

Keep an unmodified input, a deliberate change and an invariant control. Predict the expected difference first. Reopen the persistent result in a clean reader, recompute if required, export, then inspect the **delivered** bytes or native target. Test a valid stale artifact as a negative control. Separate existence, parseability and visible or measurable effect.

| Target | Discriminating observations |
| --- | --- |
| Drawing or model | Stable object, document and view IDs, transformed coordinates, preserved topology and units. Compare the issued view at old and new positions and a control outside the edit. |
| Document or sheet | Required parts, relationships, text and formula results. Render pages and check clipping, visible layers, scale and registration. An object hidden outside the crop can still appear in text extraction. |
| Image or video | Compare corresponding content regions before, during and after a change at matched resolution and color handling. Exclude letterboxing and unrelated overlays. |
| Audio | Compare designated channels, duration, windowed intensity or spectrum at the relevant transition. Check silence and unaffected intervals. |
| Archive or dataset | Inspect exact members or stable keys, values and checksums with an independent parser. Verify the published destination after staging. |

The [PDF trial](../tests/test_effects.py) renders a known change twice and detects a structurally valid stale replacement. Numerical probes complement visual inspection where the task requires layout or human review. Use permitted inspection routes.

## Preview for iterative work

Offer previews when they help the consumer decide the next action. A read-only state query can serve better than a picture. Select a cheap recipe and a final-quality check separately. Record what differs. Prefer native export, native replay or an authorized offscreen inspection of the actual state. Never fabricate evidence or assume permission to manipulate the desktop.

- **Producer.** List available recipes and prerequisites. Capture a particular revision to a fresh immutable snapshot. Include identity, recipe, engine and version, time, dimensions or units, artifacts, checksums, warnings and status. Name partial coverage and any temporary helper camera, light, test overlay or substituted asset. Isolate helpers and verify restoration. Keep source and helper identities separate.
- **Consumer.** Inspect or retrieve the latest known snapshot without triggering rendering. Return a compact machine-readable summary with revision, freshness, artifact references and limitations. A stale, missing or failed preview must be distinguishable from a successful one. A viewer does not certify an export.
- **Live use only.** Maintain a mutable head referencing a complete snapshot and an append-only history tying operation IDs, input revisions, recipes and outcomes to snapshots. Publish assets before moving the head. Protect updates with a lock or version check. On interruption reconcile head and history, retain the last good capture and expose pending or failed work.
- **Cheap status.** Return the last operation ID and outcome, reason for capture or reuse, source revision, current snapshot ID and freshness together. If the last operation failed, explicitly identify the earlier operation behind the last good snapshot. Answer without downloading assets or scanning unbounded history.
- **Refresh and comparison.** Check revision or fingerprint before rendering. Reuse an unchanged capture only for the same recipe and backend. Detect outside edits and changes during capture. Compare compatible snapshots and report added, removed or changed evidence and any incompatible settings. Bound polling, storage and retention. Never silently prune the evidence required for handoff.

For a one-shot tool one artifact and a short record usually suffice. For live integrations add discovery, capture, latest, status and optional diff or replay through the chosen interface. Test read-only retrieval, invalidation after change and interruption before publication. Use [state handling](state-and-lifecycle.md) for recovery.
