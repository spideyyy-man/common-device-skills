import json
from pathlib import Path
from urllib.parse import urlparse

FILES = {
    "Claude Code user MCP": Path(r"C:\Users\GOD\.claude.json"),
    "Gemini CLI user settings": Path(r"C:\Users\GOD\.gemini\settings.json"),
    "Gemini CLI secondary MCP config": Path(r"C:\Users\GOD\.gemini\config\mcp_config.json"),
    "Antigravity app MCP config": Path(r"C:\Users\GOD\.gemini\antigravity\mcp_config.json"),
}
for host, path in FILES.items():
    if not path.exists():
        print(f"{host}|NOT_FOUND")
        continue
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        print(f"{host}|PARSE_ERROR|{type(exc).__name__}")
        continue
    servers = data.get("mcpServers") or data.get("mcp_servers") or {}
    if not isinstance(servers, dict):
        print(f"{host}|NO_MCP_OBJECT")
        continue
    print(f"{host}|{len(servers)}|{path}")
    for name, item in servers.items():
        if not isinstance(item, dict):
            print(f"  {name}|unknown|non-object")
            continue
        target = item.get("url") or item.get("serverUrl") or item.get("httpUrl") or item.get("uri") or ""
        target_host = urlparse(target).hostname if target else ""
        transport = item.get("type") or item.get("transport") or ("http" if target else "stdio" if item.get("command") else "unknown")
        command = Path(item.get("command", "")).name if item.get("command") else target_host or "command inherited/unknown"
        print(f"  {name}|{transport}|{command}")
