"""Temporary CLI entry for pre-migration callers. See Skills #28."""
from pathlib import Path
import runpy
import sys

if __name__ == "__main__":
    script = Path(__file__).resolve().parents[3] / "nexus/arbitration/scripts/review_assignment.py"
    sys.path.insert(0, str(script.parent))
    runpy.run_path(str(script), run_name="__main__")
