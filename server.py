"""Local MCP server"""

from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

import os
import sys

os.environ.setdefault("FASTMCP_LOG_ENABLED", "false")

import mcp.server.stdio as _mcp_stdio
from core.mcp_stdio import stdio_server as _stdio_server_blank_safe

_mcp_stdio.stdio_server = _stdio_server_blank_safe

from fastmcp import FastMCP

from core.config import ROOT_DIR
from tools.file_tools import list_files, read_file
from tools.search_tools import search

mcp = FastMCP("Local Dev Assistant")

if os.environ.get("LOCAL_DEV_ASSISTANT_DEBUG"):
    print("Server started with Python:", sys.executable, file=sys.stderr)
    print("Current working directory:", os.getcwd(), file=sys.stderr)
    print("Project root (from config):", ROOT_DIR, file=sys.stderr)


@mcp.tool
async def list_files_tool(path: str | None = None) -> list[str]:
    return await list_files(path)


@mcp.tool
async def read_file_tool(file_path: str) -> str:
    return await read_file(file_path)


@mcp.tool
async def search_tool(keyword: str, path: str | None = None) -> list[str]:
    return await search(keyword, path)


if __name__ == "__main__":
    if sys.stdin.isatty():
        print(
            "Local Dev Assistant: MCP stdio server is up (blocked waiting for a client "
            "on stdin). Nothing on stdout by design—only JSON-RPC. "
            "For verbose stderr logs set LOCAL_DEV_ASSISTANT_DEBUG=1.",
            file=sys.stderr,
        )
    if os.environ.get("LOCAL_DEV_ASSISTANT_DEBUG"):
        print("FastMCP server running...", file=sys.stderr)
    mcp.run(show_banner=False)
