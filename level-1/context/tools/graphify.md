# Graphify: technical profile

This reference owns the pinned package and runtime preparation for project graph operations. Select the operation from [context](../SKILL.md#project-graph-in-everyday-work).

## Contents

- [Source and supported profile](#source-and-supported-profile)
- [Source inventory and coverage](#source-inventory-and-coverage)
- [Managed entry point](#managed-entry-point)
- [Linux and cloud project setup](graphify-linux.md)
- [Operation coverage and direct interfaces](#technical-references)
- [Prepare and verify the structural environment](#prepare-and-verify-the-structural-environment)
- [Source ledger](#source-ledger)

## Source and supported profile

- Upstream: [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify/tree/16218bfc80d4ca2799734d045039f7ed1a5fa9fb), commit **`16218bfc80d4ca2799734d045039f7ed1a5fa9fb`**, distribution **`graphifyy==0.9.103`**, executable **`graphify`** (`graphify.__main__:main`). Distribution name and executable name differ.
- License: [Apache-2.0 LICENSE](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/LICENSE); upstream also retains [LICENSE-MIT](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/LICENSE-MIT) for earlier contributions and [NOTICE](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/NOTICE): Graphify, copyright 2026 Safi Shamsi and the Graphify contributors. Preserve applicable license/notice text and identify modifications if later adopting upstream source or extraction prose. This slice vendors no upstream helper or specification; the probe is original test code calling the external package.
- Reviewed agent route: complete `graphify/skill-codex.md` and its extraction, update, query, exports, GitHub/merge, add/watch, hooks and transcription references, with corresponding implementations/tests. Windows preparation/PowerShell encoding and process-spawn differences were inspected at source level. Upstream skill instructions are evidence to assess, not an additional installed skill.
- Pinned native-language dependencies for **Linux CPython 3.12** and **Windows CPython 3.13 in UTF-8 mode** are listed in [graphify-requirements.txt](graphify-requirements.txt). The lock covers NetworkX, NumPy, PyYAML, RapidFuzz, the native grammar runtime and the language dependencies used by the pinned Graphify dispatch. Upstream allows Python 3.10 and newer. The resolved NetworkX and NumPy pins require Python 3.12 or newer. Other interpreters and platforms require a tested resolution.
- Core clustering uses NetworkX Louvain. HTML needs no Python rendering extra. SVG requires optional matplotlib/Pillow. PDF, Office and media conversion are outside this text workflow. The lock includes native language dependencies. Conversion, plotting and provider extras are outside the lock. The managed workflow uses no MCP, database, Graphify Cloud or API provider.

Earlier Python/Markdown qualification on Linux CPython 3.12.14 included structural and mixed staging, semantic reuse, cold-checkout recovery, Git publication, investigation and selected exports. Windows CPython 3.13.7 evidence included the runtime probe and a scoped Markdown project rebuild. These results describe the inputs and implementations checked at the time.

Earlier managed trials on cloud Linux Debian 13 x86_64 with CPython 3.12.16 covered cold preparation, structural and mixed refresh, directed queries, warm reuse/no-op and source/trio preservation. The [Linux smoke probe](check_graphify_linux.py) replays the recorded semantic fixture. A separate active-agent trial read the README, sample function and test from [pypa/sampleproject at 621e4974](https://github.com/pypa/sampleproject/tree/621e4974ca25ce531773def586ba3ed8e736b3fc), assembled a current mixed graph and checked the test-to-function evidence using shared tools outside that target. The trial covered the repository's Python and Markdown sources on that executor.

Direct native parser checks on Linux CPython 3.12 covered bounded fixtures for Visual Basic .NET, R, Solidity, Erlang, SQL, Terraform, OCaml, Common Lisp, Robot Framework, Dream Maker, Pascal and Groovy with the expanded lock. Compatible dependency wheels were retrieved for both supported runtime targets. Use the [compatibility checks](../operations/graphify/compatibility.md) to verify managed behavior on the actual host.

The source is pinned by commit and runtime dependencies by versions. Upstream build isolation still selects `setuptools>=83.0.0`; this is not a hash-locked wheel supply chain or a cross-host binary guarantee. Managed integrity checks detect installed files that disagree with their wheel records, not a hostile cache owner who can change both the files and their records.

## Source inventory and coverage

Use the target project's policy for discovery, structural extraction, semantic planning and currentness. Inventory eligible first-party regular UTF-8 files without NUL bytes, including code, documentation, configuration and files without extensions. Define scope and common authorities. Exclude generated artifacts, caches, sensitive material and third-party trees outside scope. The workflow uses `.graphifyignore` and project exclusions. Git ignore alone has no effect.

The pinned Graphify dispatcher selects parsers by suffix, recognized filename, header, shebang or a project language mapping. Check the inventory for actual parser support. Native discovery also omits classes such as package lockfiles, linked worktrees, installed Graphify integration files and recognized dependency or build directories. Even a source directory named `build`, `dist` or `target` can meet a native pruning rule. The build records pruned directory boundaries without enumerating their contents. An observation-only omission can change without changing the selected corpus or its identity. Sensitive paths and contents stay outside portable evidence.

The snapshot binds the relative path and canonical content of every selected source, the structural and semantic selections, the policy and consumed configuration. Inspect the ledger for parsed, empty, skipped and unsupported inputs and for actual reading receipts. A text file without a native extractor can still be read if assigned. Report collection failures and parser errors separately. A failed structural extraction blocks sealing. Successful parsing does not establish that every relationship in a source is present in the graph.

A policy supplies `scope`, `exclusions` and `authority_sources`, with `derived_paths` where the project uses additional generated directories. By default all selected text is available for semantic reading. Optional `semantic_exclusions` narrows the reading plan while preserving structural processing and snapshot binding for that text. Declared authorities remain in the semantic selection. Validate every selected semantic source through EOF and disclose the unread selection. If the policy selects zero semantic sources, a plan with zero sources, shards and fragments can seal the structural evidence after the required community interpretation. No semantic extraction is reported for an empty plan. Retained evidence keeps its original provenance.

The project's `limits` object can override the defaults below. Source and fragment limits bound individual reads, the aggregate fragment limit bounds semantic assembly, and artifact and graph limits bound whole-graph loading and export. A ceiling breach reports the applicable bound and prevents sealing a partial graph. Set overrides according to the executor's memory and expected input sizes. Choose reading shards according to actual text density and the host's output and context limits. Changing a bound changes the policy and requires reassessment.

| Policy key | Default |
|---|---:|
| `max_sources` | 10,000 |
| `max_source_bytes` | 16,777,216 (16 MiB) |
| `max_artifact_bytes` | 134,217,728 (128 MiB) |
| `max_nodes` | 100,000 |
| `max_edges` | 1,000,000 |
| `max_shards` | 4,096 |
| `max_ranges_per_shard` | 256 |
| `max_fragment_bytes` | 16,777,216 (16 MiB) |
| `max_fragment_total_bytes` | 268,435,456 (256 MiB) |

## Canonical text and runtime identity

`context-utf8-crlf-to-lf-v1` decodes qualified UTF-8 text without NUL bytes and replaces CRLF with LF. It preserves BOMs, lone CR bytes, other whitespace and final-newline presence. Binary and unsupported encodings stay outside the conversion. Canonical bytes feed source and configuration hashes, currentness checks, semantic range evidence and eligible native parsing and cache inputs. Line ranges count LF boundaries. Git settings, filters and checkout paths do not define the conversion. Raw identity remains available for exact source and publication provenance.

A lone CR remaining after conversion stays in the source identity and semantic ranges. For a file with a native extractor, the coverage ledger records `unsupported-native-line-break`. A parser can treat CR as a line break and report locations inconsistent with the LF-based ranges. Qualified LF and CRLF sources follow the normal native dispatch rules.

The complete JSON, HTML and report are sealed as LF text. Ordinary reads validate canonical buffers on either LF or CRLF checkouts without editing them. Changed content, inconsistent siblings and older schemas fail their applicable checks. A legacy generation needs a fresh build and verified evidence under the current contract. Publication still checks the exact three LF blobs from one resolved Git revision.

Runtime OS, interpreter patch and environment identify the local cache and record provenance. Reuse depends on the canonical snapshot and compatible extraction profile, including the pinned parser, algorithm and semantic contracts. A private stage can resume on another supported host after its complete snapshot, profile and structural artifact binding validate. Qualify equivalent extraction and reuse on the actual hosts using [compatibility checks](../operations/graphify/compatibility.md).

## Managed entry point

Run `python <context-tools>/graphify_run.py status|query|refresh|export|compose ...`, choosing one operation and supplying its [project arguments](graphify-read.md) or [immutable namespace manifest](graphify-export.md#compose-from-immutable-local-git-inputs). Quote the launcher path if needed. On Windows use `py` instead of `python` if that is the installed launcher; on Linux use `python3` if that is the available command. The bootstrap can run in a different Python (3.10 or newer) than the one it selects for Graphify. It checks the installed base interpreter, the Windows `py -0p` inventory (including the Python Install Manager's `py` alias) or versioned interpreters on `PATH`. It never installs Python. The [Linux and cloud route](graphify-linux.md) uses this same entry point with an independently selected target repository.

For shared-source use, locate `tools` under the selected Skills `level-1/context/`; for a local copy, use the copy's own `context/tools/` with its matching sibling resources. In both cases select the actual project and evidence (`--root`, `--policy`, and `--trio` or `--structural` as applicable), or explicit `--inputs` for composition. The shared source's map/graph is never a default target. The same command works cold and warm, without the runtime environment variables below.

- **First use:** needs a compatible installed CPython with `venv`/`ensurepip`, Git on `PATH`, GitHub and PyPI access (including build dependencies) and a writable local user cache. The launcher creates a virtual environment, installs the exact runtime requirements using pip and checks dependency consistency. It does not use user pip install settings, ambient package indexes, Python user-site packages or a global Graphify command. Normal transport proxy and certificate settings still apply.
- **Cache:** Windows `%LOCALAPPDATA%\Skills\graphify`; Linux `$XDG_CACHE_HOME/Skills/graphify` or `~/.cache/Skills/graphify`. Keep it local, user-controlled and outside all project inputs, graph/stage paths, skill sources and Python environments. A lock coordinates preparation for each interpreter/requirements identity. A ready record selects one fully verified environment at its original path. This managed slot is the warm reuse path: each call rechecks identity, isolation, package origin/commit, pins and installed file integrity without GitHub/PyPI access. Base interpreter discovery does not search for or adopt arbitrary virtual environments. A failed import or verification describes the selected environment, not whether Graphify is installed elsewhere on the machine.
- **Failure/recovery:** setup diagnostics go to stderr; stdout preserves the graph result or reports JSON `blocked` with `phase: runtime` (exit 1, no graph assessment). Correct the named prerequisite and retry the same operation. An empty or unverified cache cannot be provisioned offline. An interrupted candidate is never used; if a ready candidate no longer verifies, the launcher tries a new candidate without deleting the prior directory. Changed requirement bytes or base identity get separate slots. Remove obsolete or failed `env-*` directories manually only when no operation is active and they are not selected by a `ready.json`; the launcher does not evict them. Contact the cache owner if the directory or lock can't be opened. Do not manually edit a ready record to bypass verification.
- **Authority:** preparation writes only to the runtime cache, which must not overlap the effective Hermes home (including a custom `HERMES_HOME`). `status` and `query` preserve graph, stage and source bytes. An explicitly authorized `refresh` stages externally; `export` and `compose` write separate views only to fresh external directories. They do not replace or publish the previous trio. Retained runtime directories and the last-good graph generation are independent. Use direct-source fallback if appropriate, and report separately that the graph operation did not succeed.

## Technical references

| Inherited operation | Managed entry | Retained direct interface and boundary |
|---|---|---|
| Read or review evidence | `status` checks currentness; `query` supports entity relations, `--target` paths, `--question` context, `--impact` by relation, `--overview` and selected `--community`. Query a fresh external structural baseline explicitly with `--structural` and `--question`. | [Direct status/query and validated native analysis](graphify-read.md) and the [direct structural read](graphify-build.md#bounded-structural-stage-query) remain available. A structural answer is not a mixed generation; none of these reads updates sources, graph or learning sidecars. |
| Build, recover or maintain evidence | `refresh` checks the previous trio, builds a fresh external structural stage when needed, and uses an explicit plan, any planned fragments and bound labels to assemble and seal there. | [Direct refresh](graphify-read.md#refresh-into-an-external-stage), [build and assembly recipes](graphify-build.md), and [portable-state assessment](graphify-maintenance.md#assess-a-previous-immutable-generation) remain available. Semantic reading and interpretation are separate, source-grounded work; no provider or in-place graph replacement is implied. |
| Inspect, export or compose a separate view | `export --format graphml`, `wiki`, `obsidian` or `html --node-limit N` requires a current trio; `compose --inputs MANIFEST --output-dir DIR` binds versioned inputs to local Git objects and composes a separate view. | [Native formats, inspection and ordered bind/compose recipes](graphify-export.md) remain available. Browser inspection needs its own access; SVG needs separate plotting dependencies. Neither is an implicit step of base-runtime export. |
| Assess compatibility | Exercise the selected managed operation on the host under review. | The [explicit environment check below](#prepare-and-verify-the-structural-environment) and native probes still isolate prerequisite and operation-specific problems. An inherited low-level result does not qualify the launcher or another host. |
| Publish or recover a published generation | No managed command publishes, promotes, or rolls back the previous trio. | Follow the [maintenance and publication interfaces](graphify-maintenance.md#sealing-and-publication-model) only under separate authorization, with the exact validated stage, Git target, and lease checks. |

Executable recipes remain direct calls to the pinned package; the `probe_*.py` files extract their marked blocks for regression checks. [validate_context_fragments.py](validate_context_fragments.py) supplies the demonstrated source/range/evidence and portable-state validation gap. [view_legend.py](view_legend.py) annotates native views. Neither helper is an extraction engine, provider client or workflow dispatcher.

## Prepare and verify the structural environment

This is the direct developer/troubleshooting route for standalone native recipes and probes, not a prerequisite to `graphify_run.py`. Supply the absolute interpreter path for a verified, isolated environment outside the source tree. It may be a separately prepared task-owned environment or a verified managed interpreter selected explicitly; direct calls do not require the managed ready record. Check that environment before using it. Install only if the candidate is absent or incompatible and preparation is authorized. Offline reuse can use a verified installation; offline creation needs compatible cached artifacts. Installation requires Python/uv/Git, source/package retrieval, write access and suitable wheels/build tools.

The following setup supplies the environment for [structural staging](graphify-build.md#build-and-inspect-structural-evidence). Replace placeholders with actual absolute paths. `GRAPHIFY_OUT` is read at import time and overrides cache-root placement; use a fresh process for another corpus/output. Native cache state assumes one corpus per process.

```sh
# Replace these values with actual absolute paths; do not paste source text into shell code.
CONTEXT_PY=/absolute/task/graphify-venv/bin/python
export CONTEXT_TOOLS=/absolute/skills/context/tools
export CONTEXT_ROOT=/absolute/project
export CONTEXT_STAGE=/absolute/task/fresh-structural-stage
export GRAPHIFY_OUT="$CONTEXT_STAGE/native-cache"
export GRAPHIFY_BACKEND=none
export GRAPHIFY_QUERY_LOG_DISABLE=1
export PYTHONDONTWRITEBYTECODE=1
# Only if no verified candidate is available:
uv venv /absolute/task/graphify-venv --python 3.12
uv pip install --python "$CONTEXT_PY" -r "$CONTEXT_TOOLS/graphify-requirements.txt"
```

On Windows, use the same settings in PowerShell and enable UTF-8 mode before starting Python.

```powershell
$ContextVenv = 'C:\path\to\task\graphify-venv'
$ContextPython = Join-Path $ContextVenv 'Scripts/python.exe'
$env:CONTEXT_TOOLS = 'C:\path\to\Skills\level-1\context\tools'
$env:CONTEXT_ROOT = 'C:\path\to\project'
$env:CONTEXT_STAGE = 'C:\path\to\task\fresh-structural-stage'
$env:GRAPHIFY_OUT = Join-Path $env:CONTEXT_STAGE 'native-cache'
$env:GRAPHIFY_BACKEND = 'none'
$env:GRAPHIFY_QUERY_LOG_DISABLE = '1'
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
```

To prepare a new authorized Windows environment, run `py -3.13 -m venv $ContextVenv` and install the pins with `& $ContextPython -m pip install -r (Join-Path $env:CONTEXT_TOOLS 'graphify-requirements.txt')`.

Save the profile block as a UTF-8 Python file in the task directory. Run it with the selected interpreter, for example `& $ContextPython -I -B -X utf8 'C:\path\to\task\profile-check.py'` in PowerShell. The VCS provenance check distinguishes the pinned source from another distribution carrying the same version.

On POSIX the launcher must name the selected venv interpreter in a direct shebang or the exact pip/distlib shell trampoline used for paths with spaces or a long shebang. The check rejects unrelated executables and additional shell syntax; it does not turn an arbitrary wrapper into a trusted launcher.

```python
# context-profile-check
if not __debug__:
    raise RuntimeError("Run without Python optimization: validation must remain enabled")
import importlib.metadata as metadata
import json
import os
from pathlib import Path
import subprocess
import sys

def posix_launcher_matches(script, python):
    if any(byte in python for byte in (0, 9, 10, 13)):
        return False
    if b" " not in python and script.startswith(b"#!" + python + bytes((10,))):
        return True
    # Accept only the fixed pip/distlib trampoline, not arbitrary shell code before the interpreter.
    if any(byte in python for byte in b'"$`\\'):
        return False
    if b" " in python:
        executable = b'"' + python + b'"'
    elif any(byte in python for byte in b"';&|<>()*?[]~"):
        return False
    else:
        executable = python
    first = b"'''exec' " + executable + b' "$0" "$@"'
    return script.startswith(bytes((10,)).join((b"#!/bin/sh", first, b"' '''", b"")))

assert sys.implementation.name == "cpython", "Expected CPython"
runtime = (sys.platform, sys.version_info[:2])
assert runtime in {("linux", (3, 12)), ("win32", (3, 13))}, "Expected Linux CPython 3.12 or Windows CPython 3.13"
if sys.platform == "win32":
    assert sys.flags.utf8_mode, "Windows requires UTF-8 mode before interpreter startup"
assert metadata.version("graphifyy") == "0.9.103", "Graphify version mismatch"
origin = json.loads(metadata.distribution("graphifyy").read_text("direct_url.json") or "{}")
assert origin.get("url") == "https://github.com/Graphify-Labs/graphify.git", "Unknown package source"
assert origin.get("vcs_info", {}).get("commit_id") == "16218bfc80d4ca2799734d045039f7ed1a5fa9fb", "Source revision mismatch"
requirements = Path(os.environ["CONTEXT_TOOLS"]) / "graphify-requirements.txt"
for line in requirements.read_text(encoding="utf-8").splitlines():
    if "==" in line and not line.startswith("#"):
        name, expected = line.split("==", 1)
        assert metadata.version(name) == expected, f"Dependency mismatch: {name}"
import graphify
assert Path(graphify.__file__).resolve().is_relative_to(Path(sys.prefix).resolve()), "Import escaped candidate environment"
cli = Path(sys.executable).parent / ("graphify.exe" if sys.platform == "win32" else "graphify")
assert cli.is_file(), "Candidate CLI is missing; do not fall through to a global executable"
assert cli.resolve().is_relative_to(Path(sys.prefix).resolve()), "CLI escaped candidate environment"
if sys.platform == "win32":
    assert cli.read_bytes().startswith(b"MZ"), "Expected a Windows console launcher"
else:
    assert posix_launcher_matches(cli.read_bytes(), os.fsencode(sys.executable)), "CLI does not target the selected interpreter"
assert any(e.name == "graphify" and e.value == "graphify.__main__:main" for e in metadata.distribution("graphifyy").entry_points), "Unexpected CLI entry point"
# The entry point starts a new Python process, independent of this process's isolated startup flags.
cli_env = {name: value for name, value in os.environ.items() if not name.upper().startswith("PYTHON")}
cli_env.update(PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
version = subprocess.run([str(cli), "--version"], env=cli_env, check=True, capture_output=True,
                         encoding="utf-8", timeout=30)
assert version.stdout.strip() == "graphify 0.9.103", version.stdout
print(json.dumps({"platform": sys.platform, "python": sys.version.split()[0], "graphify": metadata.version("graphifyy"), "commit": origin["vcs_info"]["commit_id"]}))
```

Verify a new or changed runtime with the [bounded runtime probe](probe_graphify.py). It checks native detection, directed extraction, source locations, fragment ingestion, exports and queries on regular files. Use the same interpreter and the environment above.

```sh
"$CONTEXT_PY" "$CONTEXT_TOOLS/probe_graphify.py"
```

```powershell
& $ContextPython (Join-Path $env:CONTEXT_TOOLS 'probe_graphify.py')
```

Then verify the selected project inputs and outputs through the [build recipe](graphify-build.md#build-and-inspect-structural-evidence). Keep a failing candidate unchanged for diagnosis. Limit setup to the pinned packages in the isolated environment and keep the provider disabled.

## Source ledger

All pointers use the pinned upstream revision; upstream agent prose is reviewed source material, not an installed skill.

- [Agent workflow](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/skill-codex.md), [extraction specification](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/skills/codex/references/extraction-spec.md), [update reference](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/skills/codex/references/update.md), [Windows variant](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/graphify/skill-windows.md).
- [Package metadata](https://github.com/Graphify-Labs/graphify/blob/16218bfc80d4ca2799734d045039f7ed1a5fa9fb/pyproject.toml): runtime/extras, Python, entry point, licenses. `graphify/__main__.py` resolves installed version and dispatches CLI.
