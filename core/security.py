from pathlib import Path
from core.config import ROOT_DIR

def safe_path(relative_path: str | Path) -> Path:
    relative_path = Path(relative_path)
    resolved = (ROOT_DIR / relative_path).resolve()
    if not str(resolved).startswith(str(ROOT_DIR)):
        raise ValueError(f"Access denied: path escapes project root\n  attempted: {resolved}\n  root: {ROOT_DIR}")
    return resolved