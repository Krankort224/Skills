"""Local MCP stdio example. Only the launching operator sets the target and access."""
import argparse
import json
import sqlite3
from pathlib import Path

import anyio
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server
from mcp.types import CallToolResult, TextContent, Tool
from pydantic import BaseModel, ConfigDict, Field, ValidationError

from records import Records, Rejected


class Arguments(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class Scan(Arguments):
    """Read items by ascending ID. Pass next as after until next is null."""
    after: int = Field(0, ge=0, le=2**63 - 1)
    limit: int = Field(10, ge=1, le=50)


class Put(Arguments):
    """Set absolute quantity by name. Requires operator-enabled writes."""
    name: str
    quantity: int = Field(ge=0, le=1_000_000)


def reply(data, *, failed=False) -> CallToolResult:
    return CallToolResult(content=[TextContent(type="text", text=json.dumps(data))],
                          structuredContent=data, isError=failed)


async def serve(api: Records):
    server = Server("local-records")
    routes = {"scan": (Scan, api.scan), "put": (Put, api.put)}

    @server.list_tools()
    async def tools():
        return [Tool(name=name, description=model.__doc__, inputSchema=model.model_json_schema())
                for name, (model, _) in routes.items()]

    # Validate the full raw object with the advertised model before binding arguments.
    # This preserves unsupported options and keeps errors structured and redacted.
    @server.call_tool(validate_input=False)
    async def dispatch(name, arguments):
        if name not in routes:
            return reply({"error": "unknown_tool"}, failed=True)
        model, operation = routes[name]
        try:
            params = model.model_validate(arguments)
        except ValidationError as exc:
            kinds = {e["type"] for e in exc.errors(include_input=False)}
            bounds = {"less_than_equal", "greater_than_equal"}
            code = "invalid_integer" if kinds <= bounds else "invalid_arguments"
            return reply({"error": code}, failed=True)
        try:
            return reply(operation(**params.model_dump()))
        except Rejected as exc:
            return reply({"error": str(exc)}, failed=True)
        except sqlite3.Error:
            return reply({"error": "storage_error"}, failed=True)

    async with stdio_server() as streams:
        await server.run(*streams, server.create_initialization_options())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("database", type=Path)
    parser.add_argument("--write", action="store_true")
    options = parser.parse_args()
    anyio.run(serve, Records(options.database, writable=options.write))
