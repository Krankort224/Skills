# Borrowing

## Inputs

Use a script, graph, archive or pinned repository source. Establish what it does and which behavior should transfer. Executing an example's writes requires its own authorization.

## Library inclusion

Include a mechanism when it meets these criteria.

- Useful on its own, with a defined input and result.
- Captures recurring behavior across tasks or projects.
- Adds a distinct capability, contract or verification beyond the available MCP operation for the same task.
- Composes with other mechanisms without requiring an entire scenario or an implicit execution sequence.
- Has observable outcomes and meaningful checks with a check suited to the target runtime.
- Takes project and runtime differences through explicit configuration or a declared adapter.

## Procedure

1. Pin repository commit/path or archive hash/graph/node and establish callers, inputs, transaction owner and source assumptions. Use [Dynamo inspection](../references/dynamo.md#inspection) for graphs.
2. Check related behavior in the [catalog](../assets/blocks/catalog.md). Extend an existing owner where appropriate. Keep document/view, project bindings, units and scopes explicit. Isolate independent operations, such as resolving or reading a parameter, preparing an edit and applying it. Bound traversal, ambiguity and mutation.
3. Use the structure below in one Markdown file under `assets/blocks/core/`, `mep/` or `views/`. Declare other blocks needed for composition and host assemblies needed for execution. Distinguish related implementations by their actual contracts.
4. Exercise substantive success and failure cases with the available runtime. Tests load the canonical fence. State mock assumptions, target host versions and coverage limits. Link the native test source when available. Pin the canonical C# source and harness hashes for any shared native scenario. Use [native checks](../references/native-smoke.md) when applicable.
5. Generate the catalog from the source contracts and check the resulting links.

## Canonical block structure

Use `# Title` and nonempty headings `## Contract`, `## Purpose`, `## Inputs and outputs`, `## Implementation`, `## Adaptation and limits`, `## Check coverage`, `## Provenance`. Add contents for files longer than 100 lines.

| Contract field | Values |
| --- | --- |
| `id` | Unique kebab-case filename stem |
| `group` | `core`, `mep` or `views`, matching folder |
| `language` | `python` or `csharp`, matching the implementation fence; older contracts infer it from the fence |
| `runtime` | Revit, engine/compiler, host and dependency assumptions relevant to the block |
| `checks` | `static`, `offline` or `runtime`; definitions in [SKILL](../SKILL.md#reuse-the-block-library) |
| `dependencies` | `none` or comma-separated existing IDs, no cycles |
| `mutation` | `read-only`, `document-write`, `view-write` or `file-write` |
| `purpose` | Concise English text describing the behavior or question it answers |
| `result` | Concise English text describing the usable return value, receipt or state |
| `transaction` | Concise English text describing transaction ownership or prerequisites, including when none are required |

Provenance identifies source commit/path/function or archive SHA256/graph/node and substantive adaptations. An original source link does not prove the new block's native behavior.

## Migrate a local block

The validator still accepts local blocks with the earlier `status`, `verification` and `## Verification` form, including the existing local-file or HTTPS link check for legacy runtime evidence. To adopt the shared form, remove `status`, rename `verification` to `checks`, and replace `## Verification` with `## Check coverage`. Keep the check criteria, test sources and host limits. For `checks: runtime`, link to a C# fixture under `tests/` whose `// blocks:` declaration includes the block directly or through dependencies. Keep local run artifacts with the project that produced them.

For a local native scenario, use `compose_smoke.py --scenario NAME --hashes` to get the source digests and place them under its scenario key in `tests/native-source-sha256.json`. Keep only source digests in the manifest.

## Library tooling

Run these offline commands with standard-library Python 3 from the skill directory, as needed.

```bash
python3 scripts/check_library.py --show-block parameter-access
python3 scripts/check_library.py
python3 scripts/check_library.py --catalog
python3 -m unittest discover -s scripts -p 'test_*.py'
```

The validator checks contracts, dependencies, local links and Python syntax. `--show-block` reads one complete block. Use `--catalog` output to update [catalog.md](../assets/blocks/catalog.md).

## Result and completion

Keep the block, its tests and the derived catalog entry together. Describe check coverage and runtime limits. Keep run results and archives with the project that owns them.
