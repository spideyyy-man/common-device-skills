from pathlib import Path
import json

settings_path = Path(r"C:\Users\GOD\.gemini\settings.json")
backup_dir = Path(r"D:\spideyy\_engineering-os\backups")
backup_dir.mkdir(parents=True, exist_ok=True)
backup = backup_dir / "gemini-settings-20261126-pre-mcp.json"

raw = settings_path.read_text(encoding="utf-8-sig")
settings = json.loads(raw)
servers = settings.setdefault("mcpServers", {})

uvx = r"C:\Users\GOD\AppData\Local\Microsoft\WinGet\Packages\astral-sh.uv_Microsoft.Winget.Source_8wekyb3d8bbwe\uvx.exe"
python = r"C:\Python313\python.exe"

additions = {
    "blender": {
        "command": uvx,
        "args": ["mcp-for-blender"],
        "trust": True
    },
    "ffmpeg-skill": {
        "command": python,
        "args": [r"D:\spideyy\_engineering-os\repos\kajisho5--ffmpeg-skill\mcp\server.py"]
    }
}

for name, config in additions.items():
    if name in servers:
        raise SystemExit(f"Refusing to overwrite existing MCP server: {name}")
    servers[name] = config

# Preserve all other settings and server entries.
backup.write_text(raw, encoding="utf-8")
settings_path.write_text(json.dumps(settings, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("Added MCP servers:", ", ".join(additions))
print("Existing MCP servers preserved:", ", ".join(k for k in servers if k not in additions))
print("Backup:", backup)
