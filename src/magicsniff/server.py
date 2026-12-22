"""MCP entry point: exposes the functions in core.py as tools over stdio."""
from mcp.server.fastmcp import FastMCP
from . import core

mcp = FastMCP("magicsniff")
mcp.tool()(core.sniff_file)
mcp.tool()(core.sniff_bytes)

def main() -> None:
    mcp.run()

if __name__ == "__main__":
    main()
