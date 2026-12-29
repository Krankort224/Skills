"""Exercise the canonical C# transaction wrapper with offline host doubles."""
import shutil
import subprocess
import unittest

from compose_smoke import ROOT, read_block_sources


class CheckedModelEditTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("pwsh"), "PowerShell 7 required to compile C# doubles")
    def test_transaction_lifecycle(self):
        source = read_block_sources(ROOT, ["checked-model-edit"])
        doubles = (ROOT / "tests/transaction-doubles.cs").read_text(encoding="utf-8")
        result = subprocess.run(
            ["pwsh", "-NoLogo", "-NoProfile", "-NonInteractive", "-Command",
             "$ErrorActionPreference='Stop'; Add-Type -TypeDefinition ([Console]::In.ReadToEnd()); "
             "[TransactionChecks]::Test()"],
            input=doubles + "\n" + next(iter(source.values())), text=True,
            capture_output=True, timeout=60,
        )
        self.assertEqual(0, result.returncode, result.stderr + result.stdout)
