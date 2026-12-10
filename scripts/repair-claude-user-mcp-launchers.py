import json
import shutil
from datetime import datetime
from pathlib import Path

config = Path(r"C:\Users\GOD\.claude.json")
backup_dir = Path(r"D:\spideyy\_engineering-os\backups")
backup_dir.mkdir(parents=True, exist_ok=True)
stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
backup = backup_dir / f"claude-json-before-mcp-launcher-repair-{stamp}.json"
shutil.copy2(config, backup)

data = json.loads(config.read_text(encoding="utf-8"))
servers = data.setdefault("mcpServers", {})
cmd = r"C:\Windows\System32\cmd.exe"

def set_stdio(name, args):
    prior = servers.get(name, {})
    servers[name] = {
        "type": "stdio",
        "command": cmd,
        "args": ["/d", "/s", "/c", *args],
        "env": prior.get("env", {})
    }

# Use cmd.exe to host .cmd wrappers; CreateProcess cannot directly spawn batch files.
set_stdio("blender", [r"D:\spideyy\_engineering-os\bin\blender-mcp.cmd"])
set_stdio("codeburn", [r"D:\spideyy\_engineering-os\bin\codeburn.cmd", "mcp"])
set_stdio("github", [r"D:\spideyy\_engineering-os\bin\github-mcp-server.cmd"])

# Use an explicit interpreter for the already-installed FFmpeg MCP server.
ffmpeg = servers.get("ffmpeg-skill", {})
servers["ffmpeg-skill"] = {
    "type": "stdio",
    "command": r"C:\Python313\python.exe",
    "args": [r"C:\Users\GOD\.agents\skills\ffmpeg-skill\mcp\server.py"],
    "env": ffmpeg.get("env", {})
}

# Vercel is supplied by the installed Vercel plugin; do not add a duplicate
# standalone server. Supabase remains the single existing remote server.
assert len([k for k in servers if k in {"blender","codeburn","github","ffmpeg-skill"}]) == 4
config.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
check = json.loads(config.read_text(encoding="utf-8"))
for name in ("blender", "codeburn", "github", "ffmpeg-skill"):
    assert check["mcpServers"][name]["type"] == "stdio"
print(f"Backed up: {backup}")
print(f"Updated launchers: blender, codeburn, github, ffmpeg-skill")
print(f"Total user MCP servers: {len(check['mcpServers'])}")
print("Vercel remains supplied by one plugin registration; no duplicate remote endpoint added.")
