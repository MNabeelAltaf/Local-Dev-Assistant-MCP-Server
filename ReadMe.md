# Local Dev Assistant for Claude Desktop

A simple **local MCP server** that allows **Claude Desktop** to read, list, and search files in your project folder — completely locally and privately.

Perfect for asking questions about your own codebases (React, Next.js, Python, Laravel, NestJS.) without uploading anything anywhere.

## Features

- List all files in the project (with useful folders ignored)
- Read the full content of any file
- Search for keywords or text across all files
- 100% local — no cloud, no data leaves your computer
- Currently read-only (safe by default)

## Project Structure
local-dev-assistant/
├── myenv/                    # Python virtual environment
├── sample_project/           # ← Your actual codebase goes here
├── core/
│   ├── config.py
│   └── security.py
├── tools/
│   ├── file_tools.py
│   └── search_tools.py
├── server.py                 # Main FastMCP server
├── .env.example              # Project root configuration
├── requirements.txt
└── README.md


## Quick Setup

### 1. Prerequisites

- Python 3.9+
- Claude Desktop (with local MCP support)

### 2. Installation

```bash
# Create and activate virtual environment
python -m venv myenv
.\myenv\Scripts\activate      # Windows

# Install required packages
pip install fastmcp python-dotenv

# (Optional) Save installed packages
pip freeze > requirements.txt


## Add your codebase in sample_project folder, 
### Don't change or rename sample_project folder, paste all codebase inside this directory 
sample_project/
├── app/
│   └── page.tsx
├── components/
├── package.json
└── ...

## Run the server
.\myenv\Scripts\activate
python server.py


## Connect in Claude Desktop

Open Claude Desktop
Go to Settings → Connectors / Tools / Extensions
Look for "Local Dev Assistant"
If not visible → restart Claude or check claude_desktop_config.json

## Example questions to ask Claude
Show me all files in the project
...
