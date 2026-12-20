# Native C# smoke checks in Revit

## Reusing C# blocks

Use the [catalog](../assets/blocks/catalog.md) to select only the mechanisms needed for the caller. Inspect their inputs, failure behavior and transaction ownership. The offline composer emits declarations in dependency order, once per ID. No Revit installation, saved MCP modules or model access are needed for composition.

```bash
python scripts/compose_smoke.py --blocks joint-check annotation-state --output checks.cs
python scripts/compose_smoke.py --blocks takeoff-geometry fitting-check --hashes
```

Add the caller's entry point and target assembly references separately. The `IMPORTS` in [compose_smoke.py](../scripts/compose_smoke.py) cover the fixture namespaces, including `Autodesk.Revit.DB.Mechanical` for ducts. [checked-model-edit](../assets/blocks/core/checked-model-edit.md) additionally uses `RvtMcp.Plugin.SafeFailuresPreprocessor`. Check that dependency before using the block on another host.

## Fixture checks

Each test file starts with a `// blocks:` declaration. The composer resolves those IDs through the same contract graph as standalone composition. It hashes the canonical block bodies and harness, normalized to LF and stripped of outer whitespace. The submitted script hash in each record additionally identifies that specific assembly of imports, code, local fixture configuration and harness. A different configuration requires its own run to claim the same behavior.

Run each scenario separately with dedicated test inputs. Use new output filenames. Running without a config checks source hashes only. A candidate script has no verified status until the exact source passes a native run.

```bash
python scripts/compose_smoke.py
python scripts/compose_smoke.py --scenario air-terminals
python scripts/compose_smoke.py --scenario r47
python scripts/compose_smoke.py --config C:/temp/fixture.json --output C:/temp/revit-mcp-smoke.cs
```

## Baseline fixture

The configuration specifies the absolute path to an MEP template with a rectangular elbow routing rule and the absolute path to a separate test RVT with two loaded types of the same damper. Use a standalone test copy with a level, a rectangular duct type and a supply air system type. The example uses illustrative names. The writable instance parameters must drive the sizes of both connectors.

```json
{
  "DuctTemplate": "C:/temp/mechanical-test.rte",
  "AccessoryProject": "C:/temp/accessory-fixture.rvt",
  "FamilyName": "Test Rectangular Damper",
  "OldType": "500-300",
  "NewType": "800-300",
  "WidthParameter": "B",
  "HeightParameter": "H",
  "WidthMm": 800,
  "HeightMm": 300
}
```

Run the script only with dedicated fixtures. It creates a document from the template and opens the test RVT in the background. It closes both documents without saving. For the damper, it verifies the two original connections and the cross-section. Swapping B and H must cause rejection before any write. For the duct run, it checks two cross-sections, independent readback after commit, rollback following a verification failure and cancellation.

Record the Revit version, the MCP version when applicable, fixture details, command result and block hashes. After changing the code, run it in Revit again and record the new evidence. Use `--hashes` to print the current hashes.

## Direct round duct air terminal fixture

Select `--scenario air-terminals` to compose the separate smoke test for [direct attachments](../assets/blocks/mep/terminal-attachment.md). Give the test a local RFA containing an unhosted return air terminal with one rectangular End connector. The named parameters must be writable instance parameters. The cut toggle must be Yes/No and the width, height and depth must be lengths. The example uses illustrative names.

```json
{
  "TerminalFamily": "C:/temp/air-terminal-fixture.rfa",
  "TerminalType": "Test Return Grille",
  "WidthParameter": "Width",
  "HeightParameter": "Height",
  "TapParameter": "Show Tap",
  "TapDepthParameter": "Tap Depth"
}
```

```powershell
python scripts/compose_smoke.py --scenario air-terminals --config C:/temp/air-terminals.json --output C:/temp/air-terminals-smoke.cs
```

The test opens a disposable metric project document in the background and closes it without saving. It covers a two-span merge, a one-terminal standalone riser, preserved boundary joints and terminal positions, the axial quarter-turn, a diameter mismatch, a dry-run rollback and cancellation after native commit. It commits and rolls back width and cut-depth probes while checking the `Curve` connections. The fixture does not carry project tags, spot elevations or a production Dynamo graph. For a new revision use `--candidate`, then record the exact submitted source and result in the [separate evidence record](../evidence/revit-2022-mcp-air-terminals.json).

## Three fixed joints

Select `--scenario r47` and supply a JSON object with only `DuctTemplate`, an absolute path to a metric mechanical RTE. The recorded run used an English metric mechanical template with a floor plan, duct insulation, rectangular elbows, transitions and taps. The test builds a branch and trunk, then changes the route, section and tap position inside the isolated model. It checks the three external joints, unchanged far ports, fitting connections, dimensions and insulation. Missing insulation, an excessive straight length requirement and loss of a reference dimension must lead to rollback. The length thresholds are synthetic test inputs. [Native record](../evidence/revit-2022-mcp-r47.json)

## Add a native smoke scenario

For the first run of a new source revision, build the script with `--candidate`, `--config` and `--output`.

```powershell
python scripts/compose_smoke.py --candidate --config C:/temp/fixture.json --output C:/temp/revit-mcp-candidate.cs
```

For the baseline takeoff test, the same MEP template must contain round and rectangular duct types with Tap as the preferred junction type. The first rule in the selected rectangular duct type's Junctions group must specify a rectangular takeoff suitable for a round riser. The test creates a separate document from the template, adds the original takeoff and checks that it is preserved. It also checks the branch's far connection, selection of a different type from the same family, rejection of an occupied connector, rollback after a native commit and connectivity through the new takeoff after the write.

Record the result of the exact script submitted to Revit. After updating the evidence, verify that the standard build succeeds without `--candidate`.


## Evidence boundaries

The current [baseline](../evidence/revit-2022-mcp-smoke.json), [terminal](../evidence/revit-2022-mcp-air-terminals.json) and [three-joint](../evidence/revit-2022-mcp-r47.json) records belong to Revit 2022.1 build 22.1.70.9 and gateway 2.5.1. Commit results refer to disposable projects closed without saving. A group rollback can make the gateway change list incomplete. The test assertions check restoration directly.

The [earlier baseline](../evidence/historical/revit-2022-mcp-smoke.json) and [earlier terminal run](../evidence/historical/revit-2022-mcp-air-terminals.json) identify the retired code only. Neither supplies evidence for revised implementations.
