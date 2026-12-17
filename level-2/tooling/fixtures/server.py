"""Local MCP stdio example. Only the launching operator sets the target and access."""
import argparse
import json
import sqlite3
from pathlib import Path

import anyio
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server
from mcp.types import CallToolResult, TextContent, Tool
from pydantic import ValidationError

from contracts import Page, Put, Row, Scan
from records import Records, Rejected


def reply(data, *, failed=False) -> CallToolResult:
    return CallToolResult(content=[TextContent(type="text", text=json.dumps(data))],
                          structuredContent=data, isError=failed)


async def serve(api: Records):
    server = Server("local-records")
    routes = {"scan": (Scan, api.scan, Page), "put": (Put, api.put, Row)}

    @server.list_tools()
    async def tools():
        return [Tool(name=name, description=model.__doc__, inputSchema=model.model_json_schema(),
                     outputSchema=output.model_json_schema())
                for name, (model, _, output) in routes.items()]

    # Validate the full raw object with the advertised model before binding arguments.
    # This preserves unsupported options and keeps errors structured and redacted.
    @server.call_tool(validate_input=False)
    async def dispatch(name, arguments):
        if name not in routes:
            return reply({"error": "unknown_tool"}, failed=True)
        model, operation, output = routes[name]
        try:
            params = model.model_validate(arguments)
        except ValidationError as exc:
            kinds = {e["type"] for e in exc.errors(include_input=False)}
            bounds = {"less_than_equal", "greater_than_equal"}
            code = "invalid_integer" if kinds <= bounds else "invalid_arguments"
            return reply({"error": code}, failed=True)
        try:
            result = operation(**params.model_dump())
            return reply(output.model_validate(result).model_dump())
        except ValidationError:
            return reply({"error": "invalid_backend_result"}, failed=True)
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
