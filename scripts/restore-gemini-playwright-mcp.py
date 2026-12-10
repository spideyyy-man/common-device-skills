import json
import shutil
from datetime import datetime
from pathlib import Path

settings_path = Path(r"C:\Users\GOD\.gemini\settings.json")
backup_dir = Path(r"D:\spideyy\_engineering-os\backups")
stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
backup_path = backup_dir / f"gemini-settings-before-playwright-restore-{stamp}.json"
shutil.copy2(settings_path, backup_path)
data = json.loads(settings_path.read_text(encoding="utf-8"))
data.setdefault("mcpServers", {})["playwright"] = {
    "command": "npx.cmd",
    "args": ["-y", "@playwright/mcp@latest"],
    "description": "Browser automation, E2E testing, screenshots, and console inspection"
}
settings_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
check = json.loads(settings_path.read_text(encoding="utf-8"))
assert check["mcpServers"]["playwright"]["command"] == "npx.cmd"
print(f"Restored verified Playwright command. Backup: {backup_path}")
print(f"MCP servers retained: {len(check['mcpServers'])}")
