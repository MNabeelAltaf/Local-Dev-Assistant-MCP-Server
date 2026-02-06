from fastmcp import FastMCP
from tools.file_tools import list_files, read_file
from tools.search_tools import search
import sys
import os
from core.config import ROOT_DIR  

mcp = FastMCP("Local Dev Assistant")

print("Server started with Python:", sys.executable)
print("Current working directory:", os.getcwd())
print("Project root (from config):", ROOT_DIR)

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
    print("FastMCP server running...")
    mcp.run()