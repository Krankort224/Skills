"""Run a complete job independently through each interface on disposable stores."""
import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

FIX = Path(__file__).resolve().parents[1] / "fixtures"
sys.path.insert(0, str(FIX))
from records import Records, Rejected, initialize


def readback(path):
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        return db.execute("SELECT id, name, quantity FROM items ORDER BY id").fetchall()


A = {"id": 1, "name": "Канал A", "quantity": 7}
B = {"id": 2, "name": "B", "quantity": 3}
EXPECTED = [(1, "Канал A", 7), (2, "B", 3)]
STEPS = [
    ("scan", {}, {"items": [], "next": None}),
    ("put", {"name": A["name"], "quantity": 1}, dict(A, quantity=1)),
    ("put", {"name": B["name"], "quantity": 3}, B),
    ("put", {"name": A["name"], "quantity": 7}, A),
    ("put", {"name": A["name"], "quantity": 7}, A),
    ("scan", {"limit": 1}, {"items": [A], "next": 1}),
    ("scan", {"after": 1, "limit": 1}, {"items": [B], "next": None}),
    ("put", {"name": "B", "quantity": -1}, {"error": "invalid_integer"}),
    ("scan", {"limit": 0}, {"error": "invalid_integer"}),
]
DENIED = ("put", {"name": "B", "quantity": 0}, {"error": "write_denied"})


class Interfaces(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="tooling test ")
        self.addCleanup(tmp.cleanup)
        self.db = Path(tmp.name).resolve() / "каталог.sqlite"

    def test_api(self):
        initialize(self.db)
        api = Records(self.db, writable=True)
        for op, params, expected in STEPS:
            if "error" in expected:
                with self.assertRaisesRegex(Rejected, expected["error"]):
                    getattr(api, op)(**params)
            else:
                self.assertEqual(getattr(api, op)(**params), expected)
        self.assertEqual(readback(self.db), EXPECTED)
        with self.assertRaisesRegex(Rejected, "write_denied"):
            Records(self.db).put(**DENIED[1])
        with self.assertRaisesRegex(Rejected, "invalid_integer"):
            api.put("B", True)
        with self.assertRaises(FileExistsError):
            initialize(self.db)
        self.assertEqual(readback(self.db), EXPECTED)

    def cli(self, *args, code=0):
        result = subprocess.run([sys.executable, "-B", str(FIX / "records.py"),
                                 str(self.db), *args], cwd=self.db.parent,
                                capture_output=True, timeout=15)
        self.assertEqual(result.returncode, code, result.stderr)
        return json.loads(result.stdout)

    def test_cli(self):
        self.assertEqual(self.cli("scan", code=1), {"error": "storage_error"})
        self.assertFalse(self.db.exists())
        self.assertEqual(self.cli("--write", "init"), {"created": True})
        for op, params, expected in STEPS:
            args = []
            for key, value in params.items():
                if op == "scan":
                    args.append("--" + key)
                args.append(str(value))
            self.assertEqual(self.cli("--write", op, *args, code=int("error" in expected)), expected)
        self.assertEqual(readback(self.db), EXPECTED)
        self.assertEqual(self.cli("put", "B", "0", code=1), DENIED[2])
        self.assertEqual(readback(self.db), EXPECTED)

    def test_contention_and_restart(self):
        initialize(self.db)
        self.cli("--write", "put", "sample", "7")
        with closing(sqlite3.connect(self.db)) as owner:
            owner.execute("BEGIN IMMEDIATE")
            blocked = self.cli("--write", "put", "sample", "5", code=1)
            self.assertEqual(blocked, {"error": "storage_error"})
            self.assertEqual(readback(self.db), [(1, "sample", 7)])
            owner.rollback()
        self.cli("--write", "put", "sample", "5")
        self.assertEqual(self.cli("scan")["items"][0]["quantity"], 5)
        self.assertEqual(readback(self.db), [(1, "sample", 5)])


class Protocol(unittest.IsolatedAsyncioTestCase):
    def test_read_only_consumer(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp).resolve() / "records.db"

            def run():
                return subprocess.run([sys.executable, "-B", str(FIX / "snapshot.py"),
                                       str(path), "--page-size", "1"], cwd=tmp,
                                      capture_output=True, timeout=45)

            absent = run()
            self.assertEqual(absent.returncode, 1)
            self.assertEqual(json.loads(absent.stdout)["error"], "snapshot_failed")
            self.assertFalse(path.exists())
            initialize(path)
            writer = Records(path, writable=True)
            for row in (A, B):
                writer.put(row["name"], row["quantity"])
            before = path.read_bytes()
            result = run()
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout), {"items": [A, B], "count": 2})
            self.assertEqual(before, path.read_bytes())
            self.assertEqual(readback(path), EXPECTED)

    async def test_reject_bad_pages(self):
        from types import SimpleNamespace
        from unittest.mock import AsyncMock
        from snapshot import collect

        from contracts import Page, Scan
        scan = SimpleNamespace(name="scan", inputSchema=Scan.model_json_schema(),
                               outputSchema=Page.model_json_schema())
        session = AsyncMock()
        session.list_tools.return_value = SimpleNamespace(tools=[scan], nextCursor=None)
        first = SimpleNamespace(isError=False, structuredContent={"items": [A], "next": 1})
        for bad in [first, SimpleNamespace(isError=True),
                    SimpleNamespace(isError=False, structuredContent={"items": [], "next": 1}),
                    SimpleNamespace(isError=False, structuredContent={"items": [B], "next": 3})]:
            session.call_tool.side_effect = [first, bad]
            with self.assertRaises(ValueError):
                await collect(session, 1)

    async def test_reject_incompatible_catalogue(self):
        from types import SimpleNamespace
        from unittest.mock import AsyncMock
        from contracts import Page, Scan
        from snapshot import collect

        session = AsyncMock()
        good = SimpleNamespace(name="scan", inputSchema=Scan.model_json_schema(),
                               outputSchema=Page.model_json_schema())
        bad = SimpleNamespace(name="scan", inputSchema=Scan.model_json_schema(),
                              outputSchema=Page.model_json_schema())
        bad.inputSchema["properties"]["after"]["type"] = "string"
        missing = SimpleNamespace(name="scan", inputSchema=Scan.model_json_schema(), outputSchema=None)
        for tools, cursor in (([bad], None), ([missing], None), ([good], "more"), ([], None), ([good, good], None)):
            session.list_tools.return_value = SimpleNamespace(tools=tools, nextCursor=cursor)
            with self.assertRaises(ValueError):
                await collect(session, 1)
            session.call_tool.assert_not_called()

    async def test_real_stdio(self):
        import anyio
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client

        with tempfile.TemporaryDirectory(prefix="tooling rpc ") as tmp, anyio.fail_after(45):
            path = Path(tmp).resolve() / "пример.db"
            initialize(path)
            for writable in (True, False):
                args = ["-B", str(FIX / "server.py"), str(path)]
                if writable:
                    args.append("--write")
                launch = StdioServerParameters(command=sys.executable, args=args, cwd=tmp)
                async with stdio_client(launch) as streams, ClientSession(*streams) as session:
                    hello = await session.initialize()
                    print("MCP", hello.protocolVersion, "writable", writable)
                    tools = (await session.list_tools()).tools
                    outputs = {t.name: t.outputSchema for t in tools}
                    self.assertEqual(set(outputs["put"]["required"]), {"id", "name", "quantity"})
                    self.assertEqual(set(outputs["scan"]["required"]), {"items", "next"})
                    schemas = {t.name: t.inputSchema for t in tools}
                    self.assertEqual(set(schemas), {"scan", "put"})
                    self.assertEqual(set(schemas["put"]["properties"]), {"name", "quantity"})
                    self.assertEqual(set(schemas["scan"]["properties"]), {"after", "limit"})
                    for schema in schemas.values():
                        self.assertIs(schema["additionalProperties"], False)
                    for op, params, expected in STEPS if writable else [DENIED]:
                        result = await session.call_tool(op, params)
                        self.assertEqual(result.isError, "error" in expected, result)
                        self.assertEqual(result.structuredContent, expected)
                        self.assertEqual(json.loads(result.content[0].text), expected)
                    for params in ({"name": "B"}, {"name": "B", "quantity": "9"},
                                   {"name": "B", "quantity": True},
                                   {"name": "A", "quantity": 5, "dry_run": True},
                                   {"name": "A", "quantity": 2, "expected_quantity": 999},
                                   {"name": "A", "quantity": 4, "unknown_field": 1}):
                        with self.subTest(writable=writable, params=params):
                            rejected = await session.call_tool("put", params)
                            self.assertTrue(rejected.isError)
                            self.assertEqual(rejected.structuredContent, {"error": "invalid_arguments"})
                            self.assertEqual(readback(path), EXPECTED)
                    self.assertTrue((await session.call_tool("scan", {"offset": 5})).isError)
                    self.assertEqual((await session.call_tool("scan", {})).structuredContent,
                                     {"items": [A, B], "next": None})
                self.assertEqual(readback(path), EXPECTED)


if __name__ == "__main__":
    unittest.main()
