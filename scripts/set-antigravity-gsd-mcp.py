import json
import shutil
from datetime import datetime
from pathlib import Path

config = Path(r"C:\Users\GOD\.gemini\antigravity\mcp_config.json")
backup_dir = Path(r"D:\spideyy\_engineering-os\backups")
stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
backup = backup_dir / f"antigravity-mcp-before-node24-{stamp}.json"
shutil.copy2(config, backup)

data = json.loads(config.read_text(encoding="utf-8"))
servers = data.setdefault("mcpServers", {})
servers["gsd"] = {
    "command": r"C:\Windows\System32\cmd.exe",
    "args": [
        "/d", "/s", "/c",
        r"D:\spideyy\_engineering-os\bin\gsd-mcp-server.cmd"
    ]
}
config.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
check = json.loads(config.read_text(encoding="utf-8"))
assert check["mcpServers"]["gsd"]["args"][-1].endswith("gsd-mcp-server.cmd")
print(f"Antigravity GSD MCP now pins Node 24 / GSD Core 1.23.0. Backup: {backup}")
print(f"MCP servers in Antigravity config: {len(check['mcpServers'])}")
