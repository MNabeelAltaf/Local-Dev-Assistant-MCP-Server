from pathlib import Path
from core.security import safe_path
from core.config import IGNORED_DIRS, ROOT_DIR   


# ---------------- File Tools ----------------
# List all files in the sample_project directory, excluding ignored directories
async def list_files(path: str | Path = None) -> list[str]:
    """List all files in the project directory."""
    base = safe_path(Path(path) if path else ROOT_DIR)
    files = []
    for p in base.rglob("*"):
        if p.is_file() and not any(ignore in p.parts for ignore in IGNORED_DIRS):
            files.append(str(p.relative_to(base)))
    return files

# Read content of files in the sample_project directory, excluding ignored directories
async def read_file(file_path: str | Path) -> str:
    """Read the contents of a file given its relative path."""
    p = safe_path(Path(file_path))
    return p.read_text(encoding="utf-8", errors="ignore")