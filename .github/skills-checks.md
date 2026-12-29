# Regression checks

From the repository root, use Python 3.13 in a disposable environment. Install the [Python requirements](scripts/skills-requirements.txt) with `python -m pip install -r .github/scripts/skills-requirements.txt`. For the PPTX group provide Node.js 24 on PATH and `pptxgenjs@4.0.1` and `jszip@3.10.1` in NODE_PATH. The offline Revit transaction test uses PowerShell 7. The [workflow](workflows/skills-checks.yml) shows the setup.

```sh
python -B .github/scripts/skills_check.py
python -B .github/scripts/skills_check.py --changed praxis/hvac/scripts/calculators.py
python -B .github/scripts/skills_check.py --group orchestration
```

Use `--plan` to inspect selection without executing tests. The [group table](scripts/skills_check.py) declares each working directory, dependencies and required modules or command evidence. Each group gets a fresh process, temporary directory and environment. To select a separate interpreter set e.g. `SKILLS_PYTHON_ORCHESTRATION` to its absolute path. An empty local run, missing imports, absent or empty required modules, missing critical test IDs, unexpected skips and failed checks return nonzero. Keep the critical IDs in `REQUIRED` in sync with deliberate test renames. Logs distinguish failures, passes, skips and groups outside the selection. Keep run evidence in CI or task records.

On push to main and on pull requests the workflow compares the previous or base SHA to the checked-out HEAD. It includes both paths of a rename. An unavailable base or manual dispatch runs all groups. Root and shared Nexus instructions select all groups. Zone instructions select the zone. Office edits also select PDF. Register joint tests once in `GROUPS` and list additional source directories in `owners`. The existing Graphify workflows own native builds and cross-platform exchange.

## Profiles

- `normative` compares the two discipline catalogs offline. `office-release` checks the common two-edition fixture, including swapped branches, chart coverage and PDF substitutions. It uses the combined Office and PDF dependencies. Pass `--font` as for PDF. The runner forwards the path to the fixture in `SKILLS_TEST_FONT`. Native recalculation and rendering are separate checks.

- Windows exercises Project-space with temporary files. Linux runs PDF and the [joint release check](../forma/tests/README.md) with the system DejaVu Sans font. For local runs including those groups on other platforms supply `--font /path/to/DejaVuSans.ttf`. The PDF fixture skips OCR. Only the paired CI jobs use `--ci-matrix` to delegate Project-space to Windows and the two font-dependent groups to Linux. A job that only delegates checks reports no local groups.
- Use `--profile hermes` with the Hermes transport and its dependencies for the local mock payload test. Use `--profile calc` with LibreOffice for recalculation on disposable workbooks. Select the owning groups when filtering.
- Tooling accepts `--seven-zip`, `--mcp-python` and `--pdf-python` with [the corresponding executables](../praxis/tooling/tests/README.md). Its default checks the API and CLI.
- [Native Revit](../forma/revit/references/native-smoke.md), rendering in Office and agent exercises such as [Workflow scenarios](../nexus/workflow/tests/scenarios.md) require their own hosts and evidence. This command does not open live projects, dispatch agents or qualify those profiles.
