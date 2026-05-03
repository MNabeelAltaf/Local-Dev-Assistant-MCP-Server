# Connect Local Dev Assistant to Claude Desktop

This repo runs as a **local MCP server**. Claude can list, read, and search files in the **`your_project`** folder only. Nothing leaves your PC except what you send in chat.

## What you need

- **Claude Desktop** (the app, not only the website)
- **Python 3.9+**
- This repo on disk — we call that folder **`YOUR_REPO_PATH`** (e.g. `D:\python\local-dev-assistant`)

## 1. Python and packages

In a terminal, `cd` to **`YOUR_REPO_PATH`**, then:

```bash
python -m venv myenv
```

Activate the venv:

- **Windows (PowerShell):** `.\myenv\Scripts\Activate.ps1`
- **Windows (cmd):** `myenv\Scripts\activate.bat`
- **macOS / Linux:** `source myenv/bin/activate` OR `source myenv/Scripts/activate`

```bash
pip install -r requirements.txt
```

If anything is missing: `pip install fastmcp python-dotenv`.

## 2. Which folder Claude can see

1. Copy `.env.example` to `.env`.
2. Set **`PROJECT_ROOT`** to the **full path** of **`your_project`** inside this repo.
3. Put the code you want Claude to use **inside** `your_project/`.

Example `.env` line (Windows):

```env
PROJECT_ROOT=D:\python\local-dev-assistant\your_project
```

Example (Mac/Linux): same idea with a path like `/Users/you/.../your_project`.

If you change or move that folder, update **`PROJECT_ROOT`** in `.env` **and** in Claude’s config (step 3).

## 3. Tell Claude Desktop to start the server

1. Open **Claude Desktop** → **Settings** → **Developer** → **Edit Config** (opens `claude_desktop_config.json`).
2. Under **`mcpServers`**, add the block below. Replace every **`YOUR_REPO_PATH`** with your real folder.

**Windows** — use `\` in paths, and **double** each backslash inside JSON (`\\`):

```json
{
  "mcpServers": {
    "local-dev-assistant": {
      "command": "YOUR_REPO_PATH\\myenv\\Scripts\\python.exe",
      "args": ["YOUR_REPO_PATH\\server.py"],
      "cwd": "YOUR_REPO_PATH",
      "env": {
        "PROJECT_ROOT": "YOUR_REPO_PATH\\your_project",
        "PYTHONUTF8": "1",
        "PYTHONIOENCODING": "utf-8"
      }
    }
  }
}
```

**Mac / Linux** — same shape; `command` is `YOUR_REPO_PATH/myenv/bin/python`, and paths in `args`, `cwd`, and `env.PROJECT_ROOT` use `/`.

If the file already has other keys, **merge** into the existing `mcpServers` object. Keep valid JSON (no trailing commas).

3. Save the file.




## 4. Restart Claude

Fully **quit** Claude (Windows: tray icon → Quit; Mac: Quit from the menu), then open it again so it reloads the config.

c
## 5. Check it works

In a chat, open **tools** (hammer icon or similar). You should see **`list_files_tool`**, **`read_file_tool`**, **`search_tool`**.

Try: *“List all files in the project.”*

## Good to know

- Claude starts the server for you — you don’t need to run `python server.py` day to day. Manual runs are for debugging; little printed output on the terminal is normal (MCP uses stdout for the protocol).

## If something breaks

- **No tools:** Check JSON, that paths exist, and that you fully quit and reopened Claude.
- **`PROJECT_ROOT` errors:** Fix `.env` and **`env.PROJECT_ROOT`** in the config so they match.
- **Import / wrong Python:** `command` must be **`myenv\Scripts\python.exe`** (Windows) or **`myenv/bin/python`** (Mac/Linux), not system Python.

**Logs:** Windows `%APPDATA%\Claude\logs` · Mac `~/Library/Logs/Claude`

**Config file:** Windows `%APPDATA%\Claude\claude_desktop_config.json` · Mac `~/Library/Application Support/Claude/claude_desktop_config.json`

**Extra debug in a terminal:** set `LOCAL_DEV_ASSISTANT_DEBUG=1` before starting the server.
