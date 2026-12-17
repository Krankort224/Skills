"""Local MCP stdio example. The launch context alone sets the target and access."""
import argparse
import json
import sqlite3
from pathlib import Path

from mcp.server.fastmcp import FastMCP
from mcp.types import CallToolResult, TextContent
from pydantic import StrictInt

from records import Records, Rejected


def call(operation, *args) -> CallToolResult:
    try:
        data = operation(*args)
        failed = False
    except (Rejected, sqlite3.Error) as exc:
        data = {"error": str(exc) if isinstance(exc, Rejected) else "storage_error"}
        failed = True
    return CallToolResult(content=[TextContent(type="text", text=json.dumps(data))],
                          structuredContent=data, isError=failed)


def serve(api: Records):
    server = FastMCP("local-records")

    @server.tool()
    def scan(after: StrictInt = 0, limit: StrictInt = 10) -> CallToolResult:
        """Read up to 50 items by ascending ID. Pass next as after until next is null."""
        return call(api.scan, after, limit)

    @server.tool()
    def put(name: str, quantity: StrictInt) -> CallToolResult:
        """Set the absolute quantity for a named item. Requires operator-enabled writes."""
        return call(api.put, name, quantity)

    server.run(transport="stdio")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("--write", action="store_true")
    options = parser.parse_args()
    serve(Records(options.database, writable=options.write))
