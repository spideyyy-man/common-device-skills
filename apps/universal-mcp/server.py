from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from fastmcp import FastMCP

ROOT = Path(r"D:\spideyy\_engineering-os")
REGISTRY = ROOT / "registry" / "mcp-catalog.json"
HEALTH = ROOT / "registry" / "live-mcp-health-2026-12-01.json"
ALLOWED_ROOTS = [ROOT.resolve(), Path(r"C:\Users\GOD\.agents\skills").resolve()]
mcp = FastMCP("Universal Local MCP Gateway")

def _inside_allowed(path: Path) -> bool:
    resolved = path.resolve()
    return any(resolved == root or root in resolved.parents for root in ALLOWED_ROOTS)

def _load_json(path: Path) -> Any:
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))

@mcp.tool()
def gateway_status() -> dict:
    """Return gateway identity, local health, and the configured capability inventory. Read-only."""
    registry = _load_json(REGISTRY)
    health = _load_json(HEALTH)
    return {
        "gateway": "Universal Local MCP Gateway",
        "status": "online",
        "mode": "read-only",
        "host": "127.0.0.1",
        "registry_generated_at": registry.get("generated_at"),
        "registered_hosts": list(registry.get("hosts", {}).keys()),
        "capability_count": len(registry.get("servers", [])),
        "health_snapshot_date": health.get("observed_on"),
        "security": "No arbitrary shell, process execution, writes, or credential access exposed."
    }

@mcp.tool()
def list_capabilities(host: str = "") -> dict:
    """List known MCP servers and which local agent hosts have them configured. Read-only."""
    registry = _load_json(REGISTRY)
    servers = registry.get("servers", [])
    if host:
        servers = [s for s in servers if host in s.get("configured_in", [])]
    return {"hosts": registry.get("hosts", {}), "servers": servers}

@mcp.tool()
def search_engineering_resources(query: str, limit: int = 10) -> list[dict]:
    """Search filenames and short text excerpts in the Engineering OS documentation and registries."""
    q = query.strip().lower()
    if not q:
        return []
    limit = max(1, min(int(limit), 25))
    results = []
    roots = [ROOT / "docs", ROOT / "catalogs", ROOT / "constitution", ROOT / "workflows", ROOT / "standards", ROOT / "registry"]
    for base in roots:
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if not path.is_file() or path.suffix.lower() not in {".md", ".txt", ".json", ".yaml", ".yml"}:
                continue
            try:
                if path.stat().st_size > 1_000_000:
                    continue
                content = path.read_text(encoding="utf-8", errors="replace")
                pos = content.lower().find(q)
                if pos >= 0:
                    results.append({
                        "path": str(path.relative_to(ROOT)),
                        "excerpt": content[max(0, pos-180):pos+420].replace("\\r", " ").replace("\\n", " ")[:600]
                    })
                    if len(results) >= limit:
                        return results
            except OSError:
                continue
    return results

@mcp.tool()
def read_engineering_resource(relative_path: str) -> dict:
    """Read a text file only from approved Engineering OS or portable skills roots."""
    candidate = (ROOT / relative_path).resolve()
    if not _inside_allowed(candidate):
        return {"error": "Path is outside approved read-only roots."}
    if not candidate.is_file():
        return {"error": "File not found."}
    if candidate.suffix.lower() not in {".md", ".txt", ".json", ".yaml", ".yml", ".toml", ".py"}:
        return {"error": "File type is not permitted."}
    if candidate.stat().st_size > 1_000_000:
        return {"error": "File exceeds the 1 MB read limit."}
    return {"path": str(candidate), "content": candidate.read_text(encoding="utf-8", errors="replace")}

if __name__ == "__main__":
    transport = os.environ.get("UNIVERSAL_MCP_TRANSPORT", "stdio").lower()
    if transport == "http":
        mcp.run(transport="http", host="127.0.0.1", port=int(os.environ.get("UNIVERSAL_MCP_PORT", "8765")), path="/mcp")
    else:
        mcp.run(transport="stdio")
