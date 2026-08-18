"""Local MCP server"""

from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

import os
import sys

os.environ.setdefault("FASTMCP_LOG_ENABLED", "false")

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
    
    if os.environ.get("LOCAL_DEV_ASSISTANT_DEBUG"):
        print("FastMCP server running...", file=sys.stderr)
    mcp.run(
        transport="streamable-http",
        host="127.0.0.1",
        port=8000,
        show_banner=False,
    )
