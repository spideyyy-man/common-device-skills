import json
import shutil
from datetime import datetime
from pathlib import Path

settings_path = Path(r"C:\Users\GOD\.gemini\settings.json")
backup_dir = Path(r"D:\spideyy\_engineering-os\backups")
stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
backup_path = backup_dir / f"gemini-settings-before-blender-wrapper-{stamp}.json"
shutil.copy2(settings_path, backup_path)

data = json.loads(settings_path.read_text(encoding="utf-8"))
servers = data.setdefault("mcpServers", {})
servers["blender"] = {
    "command": r"C:\Windows\System32\cmd.exe",
    "args": [
        "/d", "/s", "/c",
        r"D:\spideyy\_engineering-os\bin\blender-mcp.cmd"
    ],
    "trust": True,
    "description": "Local Blender 5.3 MCP over loopback only, safe mode enabled"
}
settings_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
verified = json.loads(settings_path.read_text(encoding="utf-8"))
assert verified["mcpServers"]["blender"]["args"][-1].endswith("blender-mcp.cmd")
assert verified["mcpServers"]["blender"]["trust"] is True
print(f"Gemini Blender MCP launcher updated. Backup: {backup_path}")
print(f"MCP server count preserved: {len(verified['mcpServers'])}")
