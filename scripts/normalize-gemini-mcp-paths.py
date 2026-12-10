import json
import shutil
from datetime import datetime
from pathlib import Path

settings_path = Path(r"C:\Users\GOD\.gemini\settings.json")
backup_dir = Path(r"D:\spideyy\_engineering-os\backups")
stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
backup_path = backup_dir / f"gemini-settings-before-path-normalize-{stamp}.json"
shutil.copy2(settings_path, backup_path)

data = json.loads(settings_path.read_text(encoding="utf-8"))
servers = data.setdefault("mcpServers", {})
servers["github"] = {
    "command": r"C:\Windows\System32\cmd.exe",
    "args": [
        "/d", "/s", "/c",
        r"D:\spideyy\_engineering-os\bin\github-mcp-server.cmd"
    ],
    "trust": True,
    "description": "GitHub official MCP server using the existing authenticated gh CLI account; token fetched at runtime"
}
servers["playwright"] = {
    "command": r"C:\Windows\System32\cmd.exe",
    "args": [
        "/d", "/s", "/c",
        r"C:\Users\GOD\AppData\Roaming\fnm\node-versions\v22.12.0\installation\npx.cmd",
        "-y", "@playwright/mcp@latest"
    ],
    "description": "Playwright browser automation, E2E testing, screenshots and console inspection"
}
# Set Agent Browser to its verified, fully-qualified Windows shim.
servers["agent-browser"] = {
    "command": r"C:\Windows\System32\cmd.exe",
    "args": [
        "/d", "/s", "/c",
        r"C:\Users\GOD\AppData\Roaming\fnm\node-versions\v22.12.0\installation\agent-browser.cmd",
        "mcp"
    ],
    "description": "Agent Browser automation using the installed system Chrome fallback"
}
settings_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
verified = json.loads(settings_path.read_text(encoding="utf-8"))
assert len(verified["mcpServers"]) >= 12
assert verified["mcpServers"]["github"]["command"].endswith("cmd.exe")
assert verified["mcpServers"]["playwright"]["args"][-1] == "@playwright/mcp@latest"
print(f"Gemini MCP paths normalized. Backup: {backup_path}")
print(f"Configured MCP server count preserved: {len(verified['mcpServers'])}")
