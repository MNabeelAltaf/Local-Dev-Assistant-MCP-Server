from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()  

raw_root = os.getenv("PROJECT_ROOT")

if not raw_root:
    raise ValueError(
        "PROJECT_ROOT not found in .env file or environment variables.\n"
        "Please create .env with: PROJECT_ROOT=<path to>/your_project.\n"
        "Use the your_project folder for the codebase you want the assistant to access."
    )

ROOT_DIR = Path(raw_root).resolve()

if not ROOT_DIR.is_dir():
    raise ValueError(f"PROJECT_ROOT points to non-existing directory: {ROOT_DIR}")


IGNORED_DIRS = {
  
    ".git",
    "node_modules",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".coverage",          
    "coverage",            
    "htmlcov",

    # Python (Django / Flask / FastAPI / general)
    "venv",
    ".venv",
    "env",
    ".env",               
    ".tox",
    "dist",                
    "build",

    # JavaScript / Node / React / Vite / CRA
    "build",              
    "dist",               
    ".cache",              

    # Next.js specific
    ".next",
    ".swc",                

    # NestJS / Node backend
    "coverage",            
    "dist",                

    # Laravel / PHP
    "vendor",
    "node_modules",       
    "public/storage",     
    "storage/logs",
    "storage/framework/cache",
    "storage/framework/views",
    "storage/framework/sessions",
    "bootstrap/cache",

    # Other common dev-tool caches
    ".vscode",           
    ".idea",               
    ".vs",                
    ".fleet",
    ".nova",
    ".zed",
}

