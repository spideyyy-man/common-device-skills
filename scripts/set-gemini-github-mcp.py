import json
import shutil
from datetime import datetime
from pathlib import Path

settings_path = Path(r"C:\Users\GOD\.gemini\settings.json")
backup_dir = Path(r"D:\spideyy\_engineering-os\backups")
backup_dir.mkdir(parents=True, exist_ok=True)
stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
backup_path = backup_dir / f"gemini-settings-before-github-local-{stamp}.json"
shutil.copy2(settings_path, backup_path)

data = json.loads(settings_path.read_text(encoding="utf-8"))
servers = data.setdefault("mcpServers", {})
servers["github"] = {
    "command": r"D:\spideyy\_engineering-os\bin\github-mcp-server.cmd",
    "args": [],
    "trust": True,
    "description": "GitHub official MCP server using the existing authenticated GitHub CLI account; token is obtained at runtime"
}
settings_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
# Validate the rewritten JSON and only the intended server record.
verified = json.loads(settings_path.read_text(encoding="utf-8"))
assert verified["mcpServers"]["github"]["command"].endswith("github-mcp-server.cmd")
assert "Authorization" not in json.dumps(verified["mcpServers"]["github"])
print(f"Updated Gemini GitHub MCP entry. Backup: {backup_path}")
print(f"MCP servers preserved: {len(verified['mcpServers'])}")
