from pathlib import Path
from core.security import safe_path
from core.config import IGNORED_DIRS, ROOT_DIR  

async def search(keyword: str, path: str | Path = None) -> list[str]:
    """Search for a keyword across all project files."""
    base = safe_path(Path(path) if path else ROOT_DIR)
    matches = []

    for f in base.rglob("*"):
        if f.is_file() and not any(ignore in f.parts for ignore in IGNORED_DIRS):
            try:
                text = f.read_text(encoding="utf-8", errors="ignore")
                if keyword.lower() in text.lower():
                    matches.append(str(f.relative_to(base)))
            except:
                pass

    return matches