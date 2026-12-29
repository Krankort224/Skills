# Native C# smoke checks in Revit

## Reusing C# blocks

Use the [catalog](../assets/blocks/catalog.md) to select only the mechanisms needed for the caller. Inspect their inputs, failure behavior and transaction ownership. The offline composer emits declarations in dependency order, once per ID. No Revit installation, saved MCP modules or model access are needed for composition.

```bash
python scripts/compose_smoke.py --blocks joint-check annotation-state --output checks.cs
python scripts/compose_smoke.py --blocks takeoff-geometry fitting-check --hashes
```

Add the caller's entry point and target assembly references separately. The `IMPORTS` in [compose_smoke.py](../scripts/compose_smoke.py) cover the fixture namespaces, including `Autodesk.Revit.DB.Mechanical` for ducts. [checked-model-edit](../assets/blocks/core/checked-model-edit.md) additionally uses `RvtMcp.Plugin.SafeFailuresPreprocessor`. Check that dependency before using the block on another host.

## Fixture checks

Each test file starts with a `// blocks:` declaration. The composer resolves those IDs through the same contract graph as standalone composition. It hashes the canonical block bodies and harness, normalized to LF and stripped of outer whitespace. The [integrity manifest](../tests/native-source-sha256.json) pins those source digests per scenario. A change in fixture configuration requires a check in the actual host to establish behavior.

Run each scenario separately with dedicated test inputs. Use new output filenames. Running without a config checks source hashes only. Use the assembled script in the target native host to check behavior.

```bash
python scripts/compose_smoke.py
python scripts/compose_smoke.py --scenario transaction
python scripts/compose_smoke.py --scenario air-terminals
python scripts/compose_smoke.py --scenario r47
python scripts/compose_smoke.py --config C:/temp/fixture.json --output C:/temp/revit-mcp-smoke.cs
```

## Standalone transaction fixture

For the [transaction scenario](../tests/native-transaction.cs) supply an empty JSON object `{}` as the configuration. It needs a Revit host outside a transaction, with permission to create a temporary standalone project, edit it and close it without saving. It uses no existing document, family or test model.

```powershell
python scripts/compose_smoke.py --scenario transaction --config C:/temp/empty.json --output C:/temp/transaction.cs
```

Check the returned build, gateway, non-workshared status, cancellation and verification rejection. Expect matching returned and current statuses on the rollback probe and committed write. The fixture creates levels, reads them back, checks absence after rollback and closes the disposable document. The [C# probe](../assets/blocks/core/checked-model-edit.md) commits a child transaction before rolling back its group. For a read-only plan use [Python preflight](../assets/blocks/core/transaction-receipt.md) with `dry_run=True` and a pure callback. Never run the C# fixture for a read-only request.

Use the [offline doubles](../tests/transaction-doubles.cs) for deliberately conflicting statuses, Pending and cleanup failures. Run `python -m unittest discover -s scripts -p test_checked_model_edit.py` with PowerShell 7 installed. Run native failure paths only in a host capable of retaining the live exception and its handles until processing ends. An unresolved wrapper failure suspends fixture closure. The three MEP fixtures also have their own synchronous setup transactions. A standalone project cannot establish worksharing effects. In a separately authorized workshared test compare ownership before and after rollback independently of restored values.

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

After changing callable code or the harness, rerun the relevant scenario in Revit. Use `--hashes` to print the current source digests.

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
python scripts/compose_smoke.py --scenario transaction
python scripts/compose_smoke.py --scenario air-terminals --config C:/temp/air-terminals.json --output C:/temp/air-terminals-smoke.cs
```

The test opens a disposable metric project document in the background and closes it without saving. It checks a two-span merge, a one-terminal standalone riser, retention of the duct and terminal IDs, removal of the second span, preservation of both boundary joints and terminal positions, directions and systems, the axial quarter-turn, rejection of a diameter mismatch, dry-run rollback and cancellation after native commit. It commits and rolls back width and cut-depth probes while checking the `Curve` connections. The fixture does not carry project tags, spot elevations or a production Dynamo graph.

## Three fixed joints

Select `--scenario r47` and supply a JSON object with only `DuctTemplate`, an absolute path to a metric mechanical RTE. Use an English metric mechanical template with a floor plan, duct insulation, rectangular elbows, transitions and taps. The test builds a branch and trunk, then changes the route, section and tap position inside the isolated model. It checks the three external joints, unchanged far ports, fitting connections, dimensions and insulation. Missing insulation, an excessive straight length requirement and loss of a reference dimension must lead to rollback. The length thresholds are synthetic test inputs.

## Add a native smoke scenario

For the first run of a new source revision, build the script with `--candidate`, `--config` and `--output`.

```powershell
python scripts/compose_smoke.py --candidate --config C:/temp/fixture.json --output C:/temp/revit-mcp-candidate.cs
```

For the baseline takeoff test, the same MEP template must contain round and rectangular duct types with Tap as the preferred junction type. The first rule in the selected rectangular duct type's Junctions group must specify a rectangular takeoff suitable for a round riser. The test creates a separate document from the template, adds the original takeoff and checks that it is preserved. It also checks the branch's far connection, selection of a different type from the same family, rejection of an occupied connector, rollback after a native commit and connectivity through the new takeoff after the write.

Use `--candidate` to compose edited sources before updating their pins. Review the source changes, run the relevant native checks, update only the matching scenario digests from `--hashes`, and verify the standard composition without `--candidate`.

## Compatibility and scope

The three MEP fixtures target Revit 2022.1 build 22.1.70.9 and the rvt-mcp gateway assembly 2.5.1.0. The standalone transaction fixture targets the same Revit build with gateway 2.5.3.0. Qualify other Revit builds, gateway versions, templates and families separately. Version 1.2.1 of rvt-mcp is relevant to the [lookup table method](lookup-tables.md#compatibility-and-limits). Check the current gateway contract and dependencies before reusing any fixture through a different interface.

The baseline exercises right-angle rectangular runs in one MEP template and one rectangular accessory family with explicit temporary disconnection. The takeoff case uses one rectangular family, a 250 × 180 mm branch and a 400 mm round riser, with an existing Curve connection to preserve. An off-axis existing takeoff needs a separate check. The terminal fixture is limited to vertical round ducts and an unhosted return terminal. The three-joint fixture uses synthetic length limits and its own controlled routing preferences.

The fixture documents are disposable and closed without saving. A group rollback can make the gateway change list incomplete, so check restoration through the fixture assertions. The source manifest verifies correspondence of the listed code and harness to the local composition inputs. Native execution is required to assess behavior in the configured host.
