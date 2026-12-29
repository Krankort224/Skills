"""Run isolated Skills regression groups. See ../skills-checks.md for profiles."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from dataclasses import dataclass


ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Group:
    cwd: str
    modules: str = ""  # Space-separated unittest modules relative to cwd.
    dependencies: str = "stdlib"
    command: tuple = ()
    receipt: str = ""
    owners: tuple = ()  # Additional changes that must exercise this group.


OFFICE = ("forma/docx", "forma/pptx", "forma/xlsx", "forma/pdf")
DOCX = "python-docx lxml Pillow"
GROUPS = {
    "runner": Group(".github/scripts", "test_skills_check", owners=("nexus/workflow", "nexus/methodology")),
    "context": Group("nexus/context/tools", "test_graphify_run test_graphify_portability"),
    "orchestration": Group("nexus/orchestration/tests", "test_installation test_harness_pools", "PyYAML"),
    "architecture": Group("praxis/architecture/scripts",
                          "test_calculators test_check_skill test_housing_air_interfaces "
                          "test_site_methods test_sun_intervals test_volume_exhibition"),
    "architecture-structure": Group("praxis/architecture", command=("scripts/check_skill.py",),
                                    receipt=r'"valid": true'),
    "hvac": Group("praxis/hvac/scripts", "test_calculators test_decisions test_normative_routes"),
    "normative": Group("praxis/tests", "test_normative_catalogs",
                       owners=("praxis/architecture", "praxis/hvac")),
    "tooling": Group("praxis/tooling", command=("tests/run.py",), receipt="tooling"),
    "project-space": Group("forma/project-space/scripts", "test_file_transport", "Windows"),
    "revit-offline": Group("forma/revit/scripts",
                           "test_clr_property_access test_composer test_composition test_core_blocks "
                           "test_insulation_workset test_mep_blocks test_tools test_view_blocks"),
    "revit-catalog": Group("forma/revit", command=("scripts/check_library.py",), receipt=r'"valid": true'),
    "revit-transaction": Group("forma/revit/scripts", "test_checked_model_edit", "PowerShell 7"),
    "docx": Group("forma/docx/tests", "test_review", DOCX),
    "docx-presets": Group("forma/docx", dependencies=DOCX, command=("scripts/test_preset_view.py",),
                          receipt=r"Passed [1-9]\d* preset-view behavior checks"),
    "docx-toolkit": Group("forma/docx", dependencies=DOCX, command=("scripts/test_toolkit.py",),
                          receipt=r"Passed [1-9]\d* behavior checks across four presets"),
    "pptx": Group("forma/pptx/tests", "test_deck test_presets", "lxml openpyxl Node.js pptxgenjs jszip"),
    "xlsx": Group("forma/xlsx/tests", "test_flow test_presets", "lxml XlsxWriter"),
    "office-release": Group("forma/tests", "test_office_release",
                            "Office and PDF test dependencies, Node.js and DejaVu Sans", owners=OFFICE),
    "pdf": Group("forma/pdf", dependencies="pypdf pdfplumber pypdfium2 reportlab Pillow DejaVuSans",
                 command=("tests/check.py",), receipt=r"Passed [0-9a-f]{64} ", owners=OFFICE),
}
PROFILES = {
    "hermes": ("orchestration", {"test_harness_pools.HarnessPoolTest.test_hermes_responses_payload"}),
    "calc": ("xlsx", {"test_flow.Flow.test_zero_boundary", "test_flow.Flow.test_incomplete_sum"}),
}

# Keep safety and portability controls when discovery still finds other tests.
REQUIRED = {
    "runner": {"test_skills_check.RunnerTests.test_selection",
               "test_skills_check.RunnerTests.test_pdf_receipts",
               "test_skills_check.RunnerTests.test_completion",
               "test_skills_check.RunnerTests.test_required_cases_and_skips",
               "test_skills_check.RunnerTests.test_empty_selection_and_matrix"},
    "orchestration": {
        "test_installation.InstallationTests.test_independent_harness_modules",
        "test_installation.InstallationTests.test_relocated_runtime_package",
        "test_installation.InstallationTests.test_case_pairs",
        "test_harness_pools.HarnessPoolTest.test_codex_roles",
        "test_harness_pools.HarnessPoolTest.test_hermes_routes",
        "test_harness_pools.HarnessPoolTest.test_caller_ceiling_matrix",
    },
    "context": {
        "test_graphify_run.EntryPointTests.test_operation_help_needs_no_runtime",
        "test_graphify_run.EntryPointTests.test_refuses_managed_cache_inside_project",
        "test_graphify_run.ManagedCacheTests.test_failed_replacement_does_not_delete_last_ready_environment",
        "test_graphify_portability.CanonicalTextTests.test_only_crlf_changes_and_only_lf_separates_anchors",
    },
    "architecture": {"test_calculators.CalculatorTests.test_area_known_answer",
                     "test_check_skill.RussianRouteTests.test_record_matches_contents_revision_route_and_authority"},
    "hvac": {"test_calculators.EngineeringTests.test_mixing_at_liquid_water_boundary",
             "test_calculators.EngineeringTests.test_identical_stream_dew_boundary",
             "test_calculators.EngineeringTests.test_identical_streams_at_roundoff_limit",
             "test_calculators.CommandLineTests.test_dew_boundary_cli",
             "test_normative_routes.Routing.test_card_index_and_labels",
             "test_normative_routes.Routing.test_wrong_year_and_redirect",
             "test_normative_routes.Routing.test_internal_routes"},
    "normative": {"test_normative_catalogs.Catalogs.test_shared_designations_and_sources"},
    "project-space": {"test_file_transport.TransportTests.test_immutable_publish_confirmation_and_collision"},
    "revit-transaction": {"test_checked_model_edit.CheckedModelEditTests.test_transaction_lifecycle"},
    "revit-offline": {"test_core_blocks.CoreTests.test_failed_rollback_retains_transaction_and_statuses",
                      "test_mep_blocks.FailureAndScopeTests.test_pending_commit_keeps_owner_handle",
                      "test_mep_blocks.MepReadTests.test_iterators_preserve_filters_across_targets",
                      "test_mep_blocks.MepReadTests.test_text_is_never_a_position_or_size",
                      "test_composition.PortCompositionTests.test_scope_changes_do_not_create_or_remove_joints",
                      "test_composition.PortCompositionTests.test_replacements_and_genuine_disconnection",
                      "test_composition.CatalogTests.test_canonical_catalog_matches_contracts"},
    "docx": {"test_review.ReviewTests.test_protect_diagnostic_inputs",
             "test_review.FlowTests.test_explicit_fonts_and_exact_halves",
             "test_review.FlowTests.test_repeated_font_option",
             "test_review.FlowTests.test_reject_swapped_branches"},
    "pptx": {"test_deck.DeckTest.test_corrupt_cache_and_range",
             "test_deck.DeckTest.test_notes_master_has_own_theme"},
    "xlsx": {"test_flow.Flow.test_stale", "test_presets.Presets.test_guardrails",
             "test_flow.Flow.test_implicit_row_visibility",
             "test_flow.Flow.test_swapped_branch_formulas_with_valid_caches",
             "test_flow.Flow.test_hidden_default_and_explicit_visible_exception",
             "test_flow.Flow.test_sheet_structure_in_both_modes", "test_flow.Flow.test_swapped_branches"},
    "office-release": {"test_office_release.OfficeRelease." + case for case in (
        "test_both_editions", "test_live_xlsx_objects", "test_swapped_branches", "test_chart_and_text",
        "test_pdf_substitutions", "test_printed_inputs")},
}


def allowed_skip(name, key, reason):
    if name == "docx":
        return (sys.platform == "win32" and reason.startswith("[WinError 1314]")
                and key == "test_review.ReviewTests.test_linked_reports (kind='symlink_to')")
    if name != "context":
        return False
    if key == "test_graphify_run.WindowsDiscoveryTests.test_windowsapps_launcher_is_used_for_inventory_only":
        return sys.platform != "win32" and reason == "Windows interpreter discovery"
    if key == "test_graphify_run.EntryPointTests.test_managed_specialist_operations":
        return reason == "optional Windows integration fixture not selected"
    if key == "test_graphify_run.EntryPointTests.test_no_compatible_interpreter_is_not_a_graph_result":
        return ((sys.platform != "win32" or sys.version_info[:2] == (3, 13))
                and reason == "requires initial Windows Python other than 3.13")
    if key == "test_graphify_run.NativeProfileTests.test_native_launcher_ignores_ambient_python_home_and_path":
        return reason == "run with the verified Windows Graphify runtime"
    if key == "test_graphify_portability.NativeTextIdentityTests.test_seal_checks_legacy_and_return_exact_crlf_blobs":
        if reason == "provide the trio from a native fixture build":
            return True
    if key.startswith("test_graphify_portability.NativeTextIdentityTests."):
        return reason == "run with verified Graphify runtime"
    return (key.startswith(("test_graphify_run.NativePathTests.", "test_graphify_run.NativeHtmlTests."))
            and reason == "run with the verified Graphify runtime")


def affected(group, paths):
    if paths is None:
        return True
    owners = ("/".join(group.cwd.split("/")[:2]), *group.owners)
    for raw in paths:
        path = raw.replace("\\", "/").removeprefix("./")
        if path in ("AGENTS.md", "README.md", "nexus/AGENTS.md") or path.startswith(".github/"):
            return True
        for owner in owners:
            if path == owner.split("/")[0] + "/AGENTS.md" or path.startswith(owner + "/"):
                return True
    return False


def changed_paths(base):
    if not base or not base.strip("0"):
        return None
    if not re.fullmatch("[0-9a-f]{40}", base):
        raise ValueError("Expected a full base SHA")
    # A deletion or a rename must also test the former owner.
    diff = subprocess.run(["git", "diff", "--name-only", "-z", "--no-renames", base, "HEAD", "--"],
                          cwd=ROOT, stdout=subprocess.PIPE)
    if diff.returncode:
        print("Base unavailable, running the full suite.", flush=True)
        return None
    return [os.fsdecode(path) for path in diff.stdout.split(b"\0") if path]


def cases(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from cases(item)
        else:
            yield item


def unit(name, profiles):
    # Run inside a fresh process, keeping generic module names local to this suite.
    sys.path.insert(0, str(Path.cwd()))
    expected = GROUPS[name].modules.split()
    loaded = list(cases(unittest.defaultTestLoader.loadTestsFromNames(expected)))
    if unittest.defaultTestLoader.errors:
        raise ValueError("\n".join(unittest.defaultTestLoader.errors))
    ids = {test.id() for test in loaded}
    missing_ids = REQUIRED.get(name, set()) - ids
    if missing_ids:
        raise ValueError(f"Missing required tests: {sorted(missing_ids)}")
    excluded = set()
    for profile, (owner, optional) in PROFILES.items():
        if owner == name:
            if not optional <= ids:
                raise ValueError(f"Missing {profile} tests: {sorted(optional - ids)}")
            if profile not in profiles:
                excluded.update(optional)
    selected = [test for test in loaded if test.id() not in excluded]
    result = unittest.TextTestRunner(verbosity=2).run(unittest.TestSuite(selected))
    skipped = {test.id() for test, _ in result.skipped}
    missing = set(expected) - {test.id().split(".")[0] for test in selected if test.id() not in skipped}
    if missing:
        print("Missing or empty required modules:", sorted(missing), file=sys.stderr)
    unexpected = {test.id() for test, reason in result.skipped if not allowed_skip(name, test.id(), reason)}
    if unexpected:
        print("Unexpected skips:", sorted(unexpected), file=sys.stderr)
    if (not selected or missing or unexpected or not result.wasSuccessful() or result.expectedFailures
            or result.testsRun != len(selected)):
        return 1
    print(f"Checked {result.testsRun} cases, {len(result.skipped)} skipped")
    return 0


def execute(name, group, args, tmp):
    # Windows runners can supply an 8.3 TEMP alias. Use one spelling for
    # containment checks and the directories created by child processes.
    tmp = str(Path(tmp).resolve(strict=True))
    env = os.environ.copy()
    for key in ("PYTHONPATH", "PYTHONHOME", "PYTHONOPTIMIZE", "ISSUE24_FIXTURE", "RUN_CALC"):
        env.pop(key, None)
    env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", TMP=tmp, TEMP=tmp, TMPDIR=tmp)
    if name == "xlsx" and "calc" in args.profile:
        env["RUN_CALC"] = "1"
    if name == "office-release":
        env["SKILLS_TEST_FONT"] = str(args.font.resolve(strict=True))
    command = list(group.command)
    receipt = group.receipt
    if group.modules:
        command = [str(Path(__file__).resolve()), "--unit", name]
        for profile in args.profile:
            command.extend(["--profile", profile])
        # Only the final line belongs to this unit runner. Test output can
        # include nested or mocked suite receipts with different counts.
        receipt = r"(?m)^Checked [1-9]\d* cases, \d+ skipped\n?\Z"
    elif name == "pdf":
        command.extend([str(Path(tmp) / "pages"), str(args.font.resolve()), "--skip-ocr"])
    elif name == "tooling":
        for flag, path in (("--mcp-python", args.mcp_python), ("--seven-zip", args.seven_zip),
                           ("--pdf-python", args.pdf_python)):
            if path:
                command.extend([flag, str(path.resolve())])
    python = env.get("SKILLS_PYTHON_" + name.upper().replace("-", "_"), sys.executable)
    run = subprocess.run([python, "-B", "-X", "utf8", *command], cwd=ROOT / group.cwd, env=env,
                         capture_output=True, encoding="utf8", errors="replace", timeout=300)
    if run.returncode:
        raise ValueError(f"exit {run.returncode}\n{(run.stdout + run.stderr)[-4000:]}")
    if receipt == "tooling":
        checks = json.loads(run.stdout)["checks"]
        for key in ("api_cli", "archive", "mcp", "pdf"):
            check = checks[key]
            print(f"  tooling/{key} {check['status']} {check.get('reason', '')}")
            if key == "api_cli" or check["status"] != "omitted":
                if check["status"] != "passed" or not check["completed"]:
                    raise ValueError(f"Missing tooling results for {key}")
    else:
        match = re.search(receipt, run.stdout)
        if not match:
            raise ValueError(f"Missing completion evidence: {receipt}")
        if name == "pdf":
            for marker in ("Checked interactive objects", "Checked link destinations and JSON encoding"):
                if marker not in run.stdout.splitlines():
                    raise ValueError(f"Missing completion evidence: {marker}")
                print("  " + marker)
        for line in run.stderr.splitlines():
            if "... skipped " in line:
                print("  " + line)
        print("  " + match[0].rstrip())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--changed", nargs="+", help="repository-relative paths")
    selection.add_argument("--base", help="compare this full Git commit SHA with HEAD")
    selection.add_argument("--group", choices=GROUPS, action="append")
    selection.add_argument("--unit", choices=GROUPS, help=argparse.SUPPRESS)
    parser.add_argument("--plan", action="store_true")
    parser.add_argument("--ci-matrix", action="store_true", help="split platform checks between Windows and Linux CI")
    parser.add_argument("--profile", action="append", choices=PROFILES, default=[])
    parser.add_argument("--font", type=Path, help="DejaVuSans.ttf for PDF checks")
    parser.add_argument("--seven-zip", type=Path)
    parser.add_argument("--mcp-python", type=Path)
    parser.add_argument("--pdf-python", type=Path)
    args = parser.parse_args()
    if args.unit:
        return unit(args.unit, args.profile)
    paths = changed_paths(args.base) if args.base is not None else args.changed
    failures = []
    executed = 0
    delegated = []
    if args.ci_matrix and paths is not None and not any(affected(g, paths) for g in GROUPS.values()):
        print("No skill-specific changes, checking the runner.")
        paths, args.group = None, ["runner"]
    for name, group in GROUPS.items():
        if (args.group and name not in args.group) or not affected(group, paths):
            print(f"NOT RUN {name} (outside selection)")
            continue
        if name == "project-space" and sys.platform != "win32" and not args.group:
            if args.ci_matrix:
                delegated.append("project-space on Windows")
            print("SKIP project-space (requires Windows)")
            continue
        if name in ("pdf", "office-release") and not args.font:
            if sys.platform.startswith("linux"):
                args.font = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
            elif args.ci_matrix and sys.platform == "win32" and not args.group:
                print(f"SKIP {name} (covered by Linux CI)")
                delegated.append(f"{name} on Linux")
                continue
        print(f"{'PLAN' if args.plan else 'RUN'} {name} [{group.cwd}, {group.dependencies}]", flush=True)
        if args.plan:
            continue
        executed += 1
        try:
            if name in ("pdf", "office-release") and (not args.font or not args.font.is_file()):
                raise ValueError("missing DejaVu Sans, supply --font /path/to/DejaVuSans.ttf")
            with tempfile.TemporaryDirectory(prefix="skills-") as tmp:
                execute(name, group, args, tmp)
        except (OSError, subprocess.TimeoutExpired, ValueError, KeyError) as problem:
            print(f"FAIL {name} ({problem})", flush=True)
            failures.append(name)
        else:
            print(f"PASS {name}", flush=True)
    for profile in PROFILES:
        if profile not in args.profile:
            print(f"SKIP {profile} (optional, use --profile {profile})")
    print("NOT RUN Revit native, Office rendering, PDF OCR and agent scenarios (separate host checks)")
    if not args.plan and not executed:
        if delegated:
            print("NO LOCAL GROUPS (matrix coverage: " + ", ".join(delegated) + ")")
        else:
            print("FAIL no groups ran for this selection")
            return 1
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
