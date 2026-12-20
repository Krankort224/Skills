"""Read a small stable records fixture through its existing MCP surface, without SQL access."""
import argparse
import json
import sys
from pathlib import Path

import anyio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from contracts import Page, Scan


def check_catalogue(catalogue):
    # This dedicated consumer supports exactly one discovery page and a known contract.
    if catalogue.nextCursor is not None:
        raise ValueError("catalogue pagination unsupported")
    matches = [tool for tool in catalogue.tools if tool.name == "scan"]
    if len(matches) != 1:
        raise ValueError("missing or ambiguous scan")
    tool = matches[0]
    if tool.inputSchema != Scan.model_json_schema() or tool.outputSchema != Page.model_json_schema():
        raise ValueError("incompatible scan")


async def collect(session, limit: int):
    catalogue = await session.list_tools()
    check_catalogue(catalogue)
    after = 0
    rows = []
    for _ in range(100):
        result = await session.call_tool("scan", {"after": after, "limit": limit})
        if result.isError:
            raise ValueError("backend failure")
        page = Page.model_validate(result.structuredContent)
        if len(page.items) > limit:
            raise ValueError("oversized page")
        for item in page.items:
            if item.id <= after:
                raise ValueError("out of order or repeated ID")
            rows.append(item.model_dump())
            after = item.id
        if page.next is None:
            return rows
        if not page.items or page.next != after:
            raise ValueError("invalid cursor")
    raise ValueError("page budget exhausted")


async def snapshot(database: Path, limit: int):
    server = Path(__file__).resolve().with_name("server.py")
    launch = StdioServerParameters(command=sys.executable,
                                   args=["-B", str(server), str(database.resolve())])
    with anyio.fail_after(30):
        async with stdio_client(launch) as streams, ClientSession(*streams) as session:
            await session.initialize()
            return await collect(session, limit)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("database", type=Path)
    parser.add_argument("--page-size", type=int, default=10)
    args = parser.parse_args()
    if not 1 <= args.page_size <= 50:
        parser.error("page size must be 1 to 50")
    try:
        items = anyio.run(snapshot, args.database, args.page_size)
    except Exception:
        # A broken transport can wrap the failure in a task group. Never publish partial data.
        print(json.dumps({"error": "snapshot_failed", "check": "server, database and page budget"}))
        sys.exit(1)
    print(json.dumps({"items": items, "count": len(items)}))
