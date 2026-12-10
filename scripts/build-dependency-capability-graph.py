from __future__ import annotations

import importlib.metadata
import json
import re
import shutil
import sqlite3
import subprocess
import sys
import tomllib
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(r"D:\spideyy\_engineering-os")
REG = BASE / "registry"
DEVICE = Path(r"D:\spideyy")
JARVIS = DEVICE / "Automation and Agents" / "Jarvis"
JARVIS_BACKEND = JARVIS / "backend"
CONTROL_PLANE = DEVICE / "agent-control-plane"
PROJECT_REGISTRY = DEVICE / "PROJECT_REGISTRY.json"
GRAPH_JSON = REG / "dependency-capability-graph.json"
GRAPH_MD = BASE / "catalogs" / "dependency-capability-graph.md"


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def run(command: list[str], cwd: Path | None = None, timeout: int = 12) -> str:
    try:
        result = subprocess.run(command, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return (result.stdout or result.stderr).strip()
    except Exception as exc:
        return f"UNAVAILABLE: {type(exc).__name__}: {exc}"


def slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-") or "unnamed"


def version_tuple(value: str) -> tuple[int, ...]:
    match = re.search(r"(\d+)\.(\d+)\.(\d+)", value or "")
    return tuple(map(int, match.groups())) if match else (0, 0, 0)


nodes: dict[str, dict] = {}
edges: list[dict] = []
warnings: list[dict] = []


def add_node(node_id: str, kind: str, label: str, **attrs) -> str:
    if node_id in nodes:
        nodes[node_id].update({k: v for k, v in attrs.items() if v is not None})
        return node_id
    nodes[node_id] = {"id": node_id, "kind": kind, "label": label}
    nodes[node_id].update({k: v for k, v in attrs.items() if v is not None})
    return node_id


def add_edge(source: str, target: str, relation: str, status: str = "verified", **attrs) -> None:
    edges.append({"from": source, "to": target, "relation": relation, "status": status, **attrs})


def add_warning(code: str, severity: str, title: str, detail: str, evidence: str = "") -> None:
    warnings.append({"code": code, "severity": severity, "title": title, "detail": detail, "evidence": evidence})


skills = load_json(REG / "skills-index.json")
skill_audit = load_json(REG / "skills-audit.json")
mcp_catalog = load_json(REG / "mcp-catalog.json")
live_mcp_path = REG / "live-mcp-health-2026-12-01.json"
live_mcp = load_json(live_mcp_path) if live_mcp_path.exists() else {}
repo_catalog = load_json(REG / "repository-catalog.json")
projects = load_json(PROJECT_REGISTRY)
yaml_audit_path = REG / "skill-frontmatter-yaml-validation.json"
yaml_audit = load_json(yaml_audit_path) if yaml_audit_path.exists() else {}
antigravity_links_path = REG / "antigravity-product-skill-links.json"
antigravity_links = load_json(antigravity_links_path) if antigravity_links_path.exists() else {}
recovery_path = Path(r"D:\spideyy\AI Engineering Ecosystem\references\agent-platform-recovery-2026-12-01.json")
recovery = load_json(recovery_path) if recovery_path.exists() else {}

# Hosts and skill stores
host_defs = [
    ("claude_code", "Claude Code", "configured", r"C:\Users\GOD\.claude.json"),
    ("gemini_cli", "Gemini CLI", "configured", r"C:\Users\GOD\.gemini\settings.json"),
    ("antigravity", "Antigravity", "configured", r"C:\Users\GOD\.gemini\antigravity\mcp_config.json"),
    ("codex", "Codex", "hook_configured_mcp_inventory_not_catalogued", r"C:\Users\GOD\.codex"),
    ("chatgpt", "ChatGPT", "connected_device_files_workflow_no_native_local_mcp", None),
]
for key, label, status, path in host_defs:
    add_node(f"host:{key}", "agent_host", label, status=status, config_path=path)

store_defs = [
    ("canonical", "Portable canonical skills", r"C:\Users\GOD\.agents\skills", skill_audit["counts"]["canonical"], "verified"),
    ("claude_global", "Claude global skills", r"C:\Users\GOD\.claude\skills", skill_audit["counts"]["claude"], "verified"),
    ("gemini_alias", "Gemini CLI shared skills alias", r"C:\Users\GOD\.agents\skills", skill_audit["counts"]["canonical"], "verified_alias"),
    ("workspace_claude", "Workspace Claude skills", r"D:\spideyy\.claude\skills", None, "workspace_local"),
    ("workspace_agents", "Workspace shared skills", r"D:\spideyy\.agents\skills", None, "workspace_local"),
    ("antigravity_current", "Antigravity current global skills", r"C:\Users\GOD\.gemini\config\skills", 145, "path_verified"),
    ("antigravity_legacy", "Antigravity legacy creative skills", r"C:\Users\GOD\.gemini\antigravity\skills", 28, "preserved"),
]
for key, label, path, count, status in store_defs:
    add_node(f"skill_store:{key}", "skill_store", label, path=path, manifest_count=count, status=status)

for host, store, relation in [
    ("claude_code", "claude_global", "loads"),
    ("claude_code", "workspace_claude", "overrides_when_project_scoped"),
    ("gemini_cli", "gemini_alias", "loads"),
    ("antigravity", "antigravity_current", "loads"),
    ("antigravity", "antigravity_legacy", "preserves_legacy"),
]:
    add_edge(f"host:{host}", f"skill_store:{store}", relation, "path_verified")
add_edge("skill_store:gemini_alias", "skill_store:canonical", "directory_alias", "verified")
add_edge("host:codex", "skill_store:canonical", "shared_guidance_access", "unverified")
add_edge("host:chatgpt", "workspace:device_files", "on_demand_access", "verified")

agent_to_store = {
    "shared": "canonical",
    "claude": "claude_global",
    "gemini": "gemini_alias",
    "workspace-claude": "workspace_claude",
    "workspace-agents": "workspace_agents",
}
skill_ids: dict[str, str] = {}
for item in skills.get("skills", []):
    name = item["name"]
    sid = f"skill:{slug(name)}"
    skill_ids[name] = sid
    add_node(
        sid, "skill", name,
        copy_count=item.get("copyCount", 1),
        locations=[x.get("agent") for x in item.get("locations", [])],
        conflicting_copy=not item.get("identicalCopies", True),
        description_summary=(item.get("description", "")[:180] or None),
    )
    for location in item.get("locations", []):
        store = agent_to_store.get(location.get("agent"))
        if store:
            add_edge(f"skill_store:{store}", sid, "contains", "indexed", path=location.get("path"))

linked_names = set(antigravity_links.get("created", []))
for key in ("already_present", "existing", "verified_existing"):
    linked_names.update(antigravity_links.get(key, []) or [])
for name in sorted(linked_names):
    if name in skill_ids:
        add_edge("skill_store:antigravity_current", skill_ids[name], "curated_link", "path_verified")

# MCP servers and host registrations. Recorded health timestamps are retained.
mcp_host_keys = {"claude_code", "gemini_cli", "antigravity"}
for server in mcp_catalog.get("servers", []):
    sid = server["id"]
    statuses = server.get("status", {})
    configured = server.get("configured_in", [])
    summary = "configured_unverified"
    if any(v == "connected" for v in statuses.values()):
        summary = "connected_last_recorded_check"
    elif any(v == "needs_owner_auth" for v in statuses.values()):
        summary = "owner_auth_required"
    elif any(v == "intermittent" for v in statuses.values()):
        summary = "intermittent"
    add_node(
        f"mcp:{sid}", "mcp_server", sid,
        transport=server.get("transport"),
        endpoint_host=server.get("endpoint_host"),
        configured_in=configured,
        per_host_status=statuses,
        status=summary,
        role=server.get("role"),
    )
    for host_key in configured:
        if host_key in mcp_host_keys:
            add_edge(f"host:{host_key}", f"mcp:{sid}", "connects_to", statuses.get(host_key, "configured_unverified"))

live_server_failures = []
for host_key, host_info in live_mcp.get("hosts", {}).items():
    for sid, status in host_info.get("servers", {}).items():
        node_id = f"mcp:{sid}"
        if node_id not in nodes:
            add_node(node_id, "mcp_server", sid, transport="live_cli_discovered", status="live_observed")
        node = nodes[node_id]
        per_host = node.setdefault("per_host_status", {})
        per_host[host_key] = status
        node["live_observed_on"] = live_mcp.get("observed_on")
        if status.startswith("failed") or status == "disconnected":
            live_server_failures.append(f"{host_key}:{sid}={status}")
        if status.startswith("failed"):
            node["status"] = "failed_live_check"
        elif status == "disconnected" and node.get("status") not in ("failed_live_check",):
            node["status"] = "mixed_connected_disconnected"
        elif status == "connected" and node.get("status") in (None, "configured_unverified", "live_observed"):
            node["status"] = "connected_live_check"
        existing_edge = next((e for e in edges if e["from"] == f"host:{host_key}" and e["to"] == node_id and e["relation"] == "connects_to"), None)
        if existing_edge:
            existing_edge.update({"status": status, "observed_on": live_mcp.get("observed_on")})
        else:
            add_edge(f"host:{host_key}", node_id, "connects_to", status, observed_on=live_mcp.get("observed_on"))
    for plugin_name, status in host_info.get("plugins", {}).items():
        plugin_id = f"plugin:{plugin_name}"
        add_node(plugin_id, "host_plugin", plugin_name, status=status, live_observed_on=live_mcp.get("observed_on"))
        if not any(e["from"] == f"host:{host_key}" and e["to"] == plugin_id for e in edges):
            add_edge(f"host:{host_key}", plugin_id, "loads_plugin", status, observed_on=live_mcp.get("observed_on"))
    for connector in host_info.get("cloud_connectors", []):
        connector_id = f"connector:{slug(connector['id'])}"
        add_node(connector_id, "cloud_connector", connector.get("name", connector["id"]), provider=host_key, status=connector.get("status"), observed_on=live_mcp.get("observed_on"))
        add_edge(f"host:{host_key}", connector_id, "connects_to_cloud_connector", connector.get("status", "unknown"), observed_on=live_mcp.get("observed_on"))

for plugin in mcp_catalog.get("claude_plugins", []):
    pid = plugin["id"]
    plugin_node_id = f"plugin:{pid}"
    if plugin_node_id in nodes and nodes[plugin_node_id].get("live_observed_on"):
        nodes[plugin_node_id].update({"version": plugin.get("version"), "mcp_auth": plugin.get("mcp_auth")})
    else:
        add_node(plugin_node_id, "host_plugin", pid, version=plugin.get("version"), status=plugin.get("status"), mcp_auth=plugin.get("mcp_auth"))
    plugin_edge = next((e for e in edges if e["from"] == "host:claude_code" and e["to"] == plugin_node_id and e["relation"] == "loads_plugin"), None)
    if plugin_edge:
        plugin_edge["status"] = nodes[plugin_node_id].get("status", "unknown")
    else:
        add_edge("host:claude_code", plugin_node_id, "loads_plugin", nodes[plugin_node_id].get("status", "unknown"))

# Runtime inventory
def command_version(command: str, args: list[str]) -> tuple[str | None, str | None]:
    path = shutil.which(command)
    if not path:
        return None, None
    output = run([path, *args], timeout=8)
    return path, output.splitlines()[0] if output else "unknown"


node_path, node_output = command_version("node", ["--version"])
fnm_path = shutil.which("fnm")
if fnm_path:
    fnm_default = run([fnm_path, "default"], timeout=8).strip().splitlines()
    if fnm_default:
        managed_version = run([fnm_path, "exec", "--using", fnm_default[0], "node", "--version"], timeout=8)
        managed_path = run([fnm_path, "exec", "--using", fnm_default[0], "node", "-p", "process.execPath"], timeout=8)
        if managed_version and managed_path:
            node_output = managed_version.splitlines()[0]
            node_path = managed_path.splitlines()[0]
ffmpeg_path, ffmpeg_output = command_version("ffmpeg", ["-version"])
ollama_path, ollama_output = command_version("ollama", ["--version"])
blender_candidates = [
    Path(r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"),
    Path(r"C:\Program Files\Blender Foundation\Blender 4.5\blender.exe"),
    Path(r"C:\Program Files\Blender Foundation\Blender 4.4\blender.exe"),
]
blender_path = shutil.which("blender") or next((str(p) for p in blender_candidates if p.exists()), None)
blender_output = run([blender_path, "--version"], timeout=15).splitlines()[0] if blender_path else None
cp_package_path = CONTROL_PLANE / "package.json"
cp_package = load_json(cp_package_path) if cp_package_path.exists() else {}
node_engine = cp_package.get("engines", {}).get("node", ">=22.21.1")
node_min_match = re.search(r">=\s*(\d+\.\d+\.\d+)", node_engine)
node_minimum = version_tuple(node_min_match.group(1)) if node_min_match else (22, 21, 1)
service_probe = "$owners = @(Get-NetTCPConnection -LocalPort 8790 -State Listen -ErrorAction SilentlyContinue | Select-Object -ExpandProperty OwningProcess -Unique); $out = @(); foreach ($owner in $owners) { $p = Get-CimInstance Win32_Process -Filter ('ProcessId=' + $owner); if ($p.ExecutablePath) { $v = & $p.ExecutablePath -p 'process.version'; $out += [pscustomobject]@{version=$v;path=$p.ExecutablePath} } }; $out | ConvertTo-Json -Compress"
service_probe_output = run(["powershell.exe", "-NoProfile", "-Command", service_probe], timeout=20)
try:
    service_probe_data = json.loads(service_probe_output) if service_probe_output else None
    if isinstance(service_probe_data, list):
        service_probe_data = service_probe_data[0] if service_probe_data else None
except Exception:
    service_probe_data = None
node_service_version = (service_probe_data or {}).get("version")
node_service_path = (service_probe_data or {}).get("path")
service_version_clean = node_service_version.replace("v", "", 1) if node_service_version else None
node_shell_version = node_output.replace("v", "", 1) if node_output else None
node_mismatch = bool(service_version_clean and version_tuple(service_version_clean) < node_minimum)
chrome_candidates = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
]
chrome_path = next((str(p) for p in chrome_candidates if p.exists()), None)
jarvis_python = JARVIS_BACKEND / ".venv" / "Scripts" / "python.exe"
jarvis_python_output = run([str(jarvis_python), "--version"], timeout=8) if jarvis_python.exists() else "missing"

runtime_defs = [
    ("python_system", "Python (interactive shell)", sys.version.split()[0], "installed", sys.executable, ">=3.11"),
    ("python_jarvis", "Python (JARVIS venv)", jarvis_python_output.replace("Python ", ""), "installed", str(jarvis_python), ">=3.11"),
    ("node_shell", "Node.js (interactive shell)", node_shell_version, "version_mismatch" if node_shell_version and version_tuple(node_shell_version) < node_minimum else "installed", node_path, node_engine),
    ("node_control_plane", "Node.js (Agent Control Plane server)", service_version_clean, "not_running" if not service_version_clean else ("version_mismatch" if node_mismatch else "installed"), node_service_path, node_engine),
    ("ffmpeg", "FFmpeg", ffmpeg_output, "installed" if ffmpeg_path else "missing", ffmpeg_path, None),
    ("blender", "Blender executable", blender_output, "missing" if not blender_path else "installed", blender_path, None),
    ("ollama", "Ollama local model runtime", ollama_output, "installed" if ollama_path else "missing", ollama_path, None),
    ("sqlite", "SQLite (Python stdlib)", sqlite3.sqlite_version, "installed", "Python sqlite3 module", None),
    ("chrome", "Google Chrome", "installed" if chrome_path else None, "installed" if chrome_path else "missing", chrome_path, None),
    ("git", "Git", run(["git", "--version"], timeout=8).splitlines()[0] if shutil.which("git") else None, "installed" if shutil.which("git") else "missing", shutil.which("git"), None),
]
for rid, label, version, status, path, required in runtime_defs:
    add_node(f"runtime:{rid}", "runtime", label, version=version, status=status, path=path, required=required)

ollama_models = []
if ollama_path:
    listing = run([ollama_path, "list"], timeout=15)
    for line in listing.splitlines()[1:]:
        parts = line.split()
        if len(parts) >= 3 and not line.startswith("UNAVAILABLE"):
            ollama_models.append({"name": parts[0], "size": parts[2]})
for model in ollama_models:
    mid = f"model:{slug(model['name'])}"
    add_node(mid, "local_model", model["name"], size=model.get("size"), runtime="ollama", status="present")
    add_edge("runtime:ollama", mid, "hosts_model", "present")

# Project and source repository inventory
add_node("workspace:development", "workspace", "Development workspace", status="indexed", project_count=projects.get("project_count"))
add_node("workspace:device_files", "workspace", "Connected local device files", status="on_demand")
for project in projects.get("projects", []):
    pid = f"project:{slug(project['path'])}"
    project_path = Path(project["path"])
    manifests = [name for name in ("package.json", "pyproject.toml", "requirements.txt", "Cargo.toml", "go.mod") if (project_path / name).is_file()]
    add_node(
        pid, "project", project.get("name", project_path.name),
        path=project.get("path"),
        github_origin=project.get("github_origin"),
        classification=project.get("classification"),
        activity=project.get("activity"),
        manifest_types=manifests,
        inventory_only=True,
    )
    add_edge("workspace:development", pid, "contains_project", "inventory")

add_node("source_vault", "source_vault", "Engineering OS source checkout vault", status="reference_only", path=repo_catalog.get("sourceVault"))
repo_ids: dict[str, str] = {}
for repo in repo_catalog.get("repositories", []):
    rid = f"repo:{slug(repo['path'])}"
    repo_ids[repo.get("name", Path(repo["path"]).name)] = rid
    add_node(
        rid, "source_repository", repo.get("name", Path(repo["path"]).name),
        path=repo.get("path"), remote=repo.get("remote"), branch=repo.get("branch"),
        commit=repo.get("commit"), dirty=repo.get("dirty"), dirty_entries=repo.get("dirtyEntries"),
        skill_file_count=repo.get("skillFileCount"), has_package_json=repo.get("hasPackageJson"),
        has_python_manifest=repo.get("hasPythonManifest"), source_checkout_only=True,
    )
    add_edge("source_vault", rid, "contains_reference_checkout", "catalogued")

# Applications and data stores
apps = [
    ("jarvis", "JARVIS", str(JARVIS), "verified", "Local assistant/orchestrator; backend regression and doctor pass"),
    ("agent_control_plane", "Agent Control Plane", str(CONTROL_PLANE), "partial_runtime_mismatch", "Lifecycle reporting and dashboard; no external task dispatch"),
    ("engineering_os", "Engineering OS", str(BASE), "catalogued", "Portable standards, skills, capability packs and registries"),
    ("edit2", "EDIT2", r"D:\spideyy\Automation and Agents\EDIT2", "inventory_only", "Creative video editing and production workflow"),
    ("openmontage", "OpenMontage", r"D:\spideyy\OpenMontage", "inventory_only", "Open-source montage/video workflow"),
    ("sentinel", "Sentinel", r"D:\spideyy\Software Development\Sentinel", "inventory_only", "Agent/system operations project"),
    ("system_command_center", "System Command Center", r"D:\spideyy\Software Development\system-command-center", "inventory_only", "Local operations dashboard"),
]
for app_id, label, path, status, note in apps:
    add_node(f"app:{app_id}", "application", label, path=path, status=status, note=note)

data_defs = [
    ("jarvis_db", "JARVIS SQLite database", r"C:\Users\GOD\.jarvis\jarvis.db", "wal_database"),
    ("agent_ledger", "External agent lifecycle JSONL ledger", r"D:\spideyy\.agent-control\agent-events.jsonl", "append_only_canonical"),
    ("hook_diagnostics", "Agent hook diagnostics", r"D:\spideyy\.agent-control\hook-diagnostics.jsonl", "metadata_only"),
    ("project_registry", "Project registry", str(PROJECT_REGISTRY), "generated_inventory"),
    ("skills_index", "Skill index", str(REG / "skills-index.json"), "generated_inventory"),
    ("mcp_catalog", "MCP catalog", str(REG / "mcp-catalog.json"), "sanitized_config_inventory"),
]
for did, label, path, status in data_defs:
    add_node(f"data:{did}", "data_store", label, path=path, status=status)

for app, data, relation in [
    ("jarvis", "jarvis_db", "reads_writes"),
    ("jarvis", "agent_ledger", "reads_metadata_projection"),
    ("agent_control_plane", "agent_ledger", "appends_lifecycle_events"),
    ("agent_control_plane", "hook_diagnostics", "appends_diagnostics"),
    ("engineering_os", "project_registry", "maintains"),
    ("engineering_os", "skills_index", "maintains"),
    ("engineering_os", "mcp_catalog", "maintains"),
]:
    add_edge(f"app:{app}", f"data:{data}", relation, "verified")

# JARVIS Python direct and optional dependencies, with installed-version evidence.
pyproject_path = JARVIS_BACKEND / "pyproject.toml"
pyproject = tomllib.loads(pyproject_path.read_text(encoding="utf-8")) if pyproject_path.exists() else {}
project_meta = pyproject.get("project", {})
dep_groups = {"base": project_meta.get("dependencies", [])}
dep_groups.update(project_meta.get("optional-dependencies", {}))
for group, requirements in dep_groups.items():
    for requirement in requirements:
        match = re.match(r"\s*([A-Za-z0-9_.-]+)", requirement)
        if not match:
            continue
        package = match.group(1)
        installed = None
        if jarvis_python.exists():
            probe = run([str(jarvis_python), "-c", f"import importlib.metadata as m; print(m.version({package!r}))"], timeout=8)
            if probe and not probe.startswith("UNAVAILABLE:") and "PackageNotFoundError" not in probe:
                installed = probe.splitlines()[-1]
        else:
            try:
                installed = importlib.metadata.version(package)
            except importlib.metadata.PackageNotFoundError:
                installed = None
        status = "installed" if installed else "declared_not_installed"
        dep_id = f"dependency:jarvis:{slug(package)}"
        add_node(dep_id, "python_dependency", package, requirement=requirement, installed_version=installed, status=status, group=group)
        add_edge("app:jarvis", dep_id, "depends_on", status, dependency_group=group)

def add_project_manifest_dependencies(app_id: str, root: Path) -> None:
    if not root.exists():
        return
    package_files = []
    root_package = root / "package.json"
    if root_package.is_file():
        package_files.append(root_package)
    for pattern in ("apps/*/package.json", "packages/*/package.json"):
        package_files.extend(sorted(root.glob(pattern)))
    for package_file in package_files:
        try:
            package_data = load_json(package_file)
        except Exception:
            add_warning("manifest_parse_error", "medium", "A package.json could not be parsed", str(package_file), str(package_file))
            continue
        scope = package_file.parent.relative_to(root).as_posix() or "root"
        for group in ("dependencies", "devDependencies", "optionalDependencies", "peerDependencies"):
            for package, requirement in package_data.get(group, {}).items():
                installed_dir = root / "node_modules" / package
                if not installed_dir.exists():
                    installed_dir = package_file.parent / "node_modules" / package
                installed_version = None
                installed_manifest = installed_dir / "package.json"
                if installed_manifest.is_file():
                    try:
                        installed_version = load_json(installed_manifest).get("version")
                    except Exception:
                        pass
                if installed_version:
                    status = "installed"
                elif (root / "package-lock.json").exists() or (root / "pnpm-lock.yaml").exists() or (root / "yarn.lock").exists():
                    status = "lockfile_present_not_verified"
                else:
                    status = "declared_only"
                dep_id = f"dependency:{app_id}:{slug(scope)}:{slug(package)}"
                add_node(dep_id, "node_dependency", package, requirement=requirement, installed_version=installed_version, status=status, group=group, package_scope=scope)
                add_edge(f"app:{app_id}", dep_id, "depends_on", status, dependency_group=group, source_file=str(package_file))
    requirement_files = [root / "requirements.txt", root / "requirements-dev.txt"]
    venv_python = root / ".venv" / "Scripts" / "python.exe"
    if not venv_python.exists():
        venv_python = root / ".venv" / "bin" / "python"
    for requirements_file in requirement_files:
        if not requirements_file.is_file():
            continue
        for line in requirements_file.read_text(encoding="utf-8", errors="replace").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or line.startswith(("-", "git+")):
                continue
            match = re.match(r"([A-Za-z0-9_.-]+)", line)
            if not match:
                continue
            package = match.group(1)
            installed_version = None
            if venv_python.exists():
                probe = run([str(venv_python), "-c", f"import importlib.metadata as m; print(m.version({package!r}))"], timeout=8)
                if probe and not probe.startswith("UNAVAILABLE:") and "PackageNotFoundError" not in probe:
                    installed_version = probe.splitlines()[-1]
            status = "installed" if installed_version else "declared_only"
            dep_id = f"dependency:{app_id}:python:{slug(package)}"
            add_node(dep_id, "python_dependency", package, requirement=line, installed_version=installed_version, status=status, group="requirements", source_file=str(requirements_file))
            add_edge(f"app:{app_id}", dep_id, "depends_on", status, dependency_group="requirements", source_file=str(requirements_file))


for app_id, root in [
    ("edit2", Path(r"D:\spideyy\Automation and Agents\EDIT2")),
    ("openmontage", Path(r"D:\spideyy\OpenMontage")),
    ("sentinel", Path(r"D:\spideyy\Software Development\Sentinel")),
    ("system_command_center", Path(r"D:\spideyy\Software Development\system-command-center")),
]:
    add_project_manifest_dependencies(app_id, root)

# Agent Control Plane has no third-party npm dependencies; its engine requirement is explicit.
cp_engine = node_engine
add_node("dependency:agent_control_plane:node_engine", "runtime_constraint", "Agent Control Plane Node engine", requirement=cp_engine, installed_server_version=service_version_clean, status="version_mismatch" if node_mismatch else "compatible")
add_edge("app:agent_control_plane", "dependency:agent_control_plane:node_engine", "requires_runtime_constraint", "version_mismatch" if node_mismatch else "compatible")
for group in ("dependencies", "devDependencies", "optionalDependencies"):
    for package, requirement in cp_package.get(group, {}).items():
        dep_id = f"dependency:agent_control_plane:{slug(package)}"
        add_node(dep_id, "node_dependency", package, requirement=requirement, status="declared")
        add_edge("app:agent_control_plane", dep_id, "depends_on", "declared", dependency_group=group)

for app, runtime in [
    ("jarvis", "python_jarvis"), ("jarvis", "sqlite"), ("jarvis", "ollama"),
    ("agent_control_plane", "node_control_plane"), ("agent_control_plane", "ollama"),
    ("edit2", "node_shell"), ("edit2", "ffmpeg"),
    ("openmontage", "ffmpeg"), ("openmontage", "python_system"),
    ("sentinel", "node_shell"), ("system_command_center", "node_shell"),
]:
    add_edge(f"app:{app}", f"runtime:{runtime}", "requires_runtime", nodes[f"runtime:{runtime}"]["status"])

for app, model_name, relation in [
    ("jarvis", "jarvis-model-latest", "uses_chat_model"),
    ("jarvis", "qwen3-embedding-0-6b", "uses_embedding_model"),
]:
    model_id = f"model:{model_name}"
    if model_id in nodes:
        add_edge(f"app:{app}", model_id, relation, "verified_by_doctor_or_memory_tests")

# Capability nodes and their dependencies
capabilities = [
    ("product_discovery", "Product discovery / PRD", "available_unverified", ["brainstorming", "planning-with-files", "writing-plans", "scope"], [], ["engineering_os"], [], "Guidance exists; live cross-host activation and product challenge remain pending."),
    ("design_system", "Design direction / design systems", "available_unverified", ["ui-ux-pro-max", "design-taste-frontend", "impeccable", "design-system", "figma", "21st-ui-build"], ["figma"], ["engineering_os"], [], "20 selected skills resolve across four host paths; live model activation is not proven."),
    ("frontend_implementation", "Frontend implementation", "available_unverified", ["fullstack-production-engineering", "vercel-react-best-practices", "shadcn", "modern-web-design"], ["agent-browser", "chrome-devtools"], ["engineering_os"], ["node_shell"], "Skills and tools are present; no end-to-end product challenge has passed."),
    ("three_d_web", "3D web / spatial scenes", "available_unverified", ["react-three-fiber", "threejs-r3f-engineering", "threejs-webgl", "web3d-integration-patterns", "lightweight-3d-effects", "spline-interactive"], ["chrome-devtools"], ["engineering_os"], [], "Web 3D skills are indexed; live build challenge remains pending."),
    ("blender_asset_pipeline", "Blender asset authoring / export", "partial", ["blender-core", "blender-director", "blender-web-pipeline", "blender-export-pipelines", "blender-asset-qa"], ["blender"], ["engineering_os"], ["blender"], "Blender 5.3 is installed; Claude and Gemini MCPs are connected with add-on protocol 17; an end-to-end export benchmark remains."),
    ("backend_database", "Backend / database engineering", "partial", ["fullstack-production-engineering", "production-architecture", "neon-postgres", "neon-auth", "neon-functions"], ["neon", "supabase"], ["jarvis", "agent_control_plane"], ["python_jarvis", "sqlite"], "JARVIS core dependency-focused tests pass; external database providers still require owner auth in some hosts."),
    ("finance_productivity", "Finance / productivity domain", "domain_skill_gap", ["fullstack-production-engineering", "production-architecture"], [], ["engineering_os"], [], "No dedicated finance-budget or task-management domain skill found in the current name/description scan."),
    ("browser_e2e", "Browser automation / E2E", "partial", ["webapp-testing", "agent-browser", "chrome-devtools", "dogfood", "qa-review"], ["agent-browser", "chrome-devtools", "playwright"], ["engineering_os"], ["chrome"], "Agent Browser, Chrome DevTools and Playwright connected in last check; browser E2E acceptance remains."),
    ("accessibility", "Accessibility / UX validation", "available_unverified", ["a11y-debugging", "ui-ux-pro-max", "web-design-guidelines"], ["chrome-devtools"], ["engineering_os"], ["chrome"], "WCAG guidance and browser inspection exist; project-specific audits remain."),
    ("security", "Application security", "partial", ["security-audit", "fullstack-production-engineering"], [], ["engineering_os", "jarvis"], [], "Security skill and standards are present; credential and ASVS mapping across all apps remain."),
    ("performance", "Performance engineering", "available_unverified", ["debug-optimize-lcp", "asset-optimization", "vercel-optimize", "gsap-performance", "animation-performance"], ["chrome-devtools"], ["engineering_os"], ["chrome"], "Skills and DevTools are present; project-specific budgets and benchmarks remain."),
    ("deployment_operations", "Deployment / operations", "available_unverified", ["vercel", "deploy-to-vercel", "production-architecture"], ["vercel", "github"], ["engineering_os"], [], "Vercel is connected; production deploy, rollback and access-control benchmarks remain."),
    ("product_critique", "Independent product critique", "available_unverified", ["21st-ui-review", "impeccable", "dogfood", "qa-review"], [], ["engineering_os"], [], "Review skills and scorecards exist; independent product challenge remains."),
    ("local_ai_assistant", "Local AI assistant / orchestration", "verified", ["ai-agentic-systems", "openjarvis", "agent-browser"], ["context7", "agent-browser"], ["jarvis"], ["python_jarvis", "ollama", "sqlite"], "JARVIS doctor passed; local model native tool calling verified."),
    ("voice_io", "Voice input / output", "partial", ["openjarvis"], ["ffmpeg-skill"], ["jarvis"], ["ffmpeg"], "Synthetic and unit tests pass; real microphone/wake-word acceptance remains."),
    ("shared_memory", "Persistent memory / retrieval", "verified", ["openjarvis"], [], ["jarvis"], ["sqlite", "ollama"], "Embedding migration, integrity and recall/leak tests passed."),
    ("agent_lifecycle_reporting", "Cross-agent lifecycle reporting", "verified_live_signals", ["ai-agentic-systems", "planning-with-files"], [], ["agent_control_plane", "jarvis"], ["node_control_plane"], "Claude, Gemini and Antigravity real-session lifecycle signals confirmed; DeviceOS Python hook generator and Gemini end hooks repaired."),
    ("external_worker_dispatch", "External worker dispatch", "not_implemented", ["dispatching-parallel-agents", "subagent-driven-development"], [], ["jarvis"], [], "JARVIS internal delegation exists; cross-runtime CLI dispatch remains explicitly gated and unimplemented."),
    ("video_editing", "Video editing / clipping", "partial", ["edit2-autonomous-video-production", "openmontage-production", "ffmpeg-skill", "blender-video-editing"], ["ffmpeg-skill"], ["edit2", "openmontage"], ["ffmpeg"], "FFmpeg 9 is installed; no full production benchmark has passed."),
    ("motion_graphics", "Motion graphics / animation", "available_unverified", ["gsap-react", "gsap-performance", "animation-performance", "blender-animation"], ["ffmpeg-skill"], ["edit2"], ["ffmpeg"], "Blender 5.3 and its MCP are connected; motion and export benchmarks remain."),
    ("seo_digital_marketing", "SEO optimization", "available_unverified", ["seo", "seo-agentic", "seo-content", "seo-audit"], [], ["engineering_os"], [], "SEO skill family is indexed; no live site audit or ranking challenge has passed."),
    ("social_media_marketing", "Social media marketing", "source_available_not_installed", [], [], ["engineering_os"], [], "An Instagram agent skill source checkout exists, but it is not installed in the active skill stores.")
]
for cid, label, status, skill_names, mcp_names, app_names, runtime_names, note in capabilities:
    add_node(f"capability:{cid}", "capability", label, status=status, note=note)
    for name in skill_names:
        if name in skill_ids:
            add_edge(f"capability:{cid}", skill_ids[name], "enabled_by_skill", "indexed")
        else:
            add_warning("missing_skill_reference", "medium", f"Missing skill reference: {name}", f"{label} references {name}, which is not present in the refreshed index.", "skills-index.json")
    for name in mcp_names:
        if f"mcp:{name}" in nodes:
            add_edge(f"capability:{cid}", f"mcp:{name}", "enabled_by_mcp", nodes[f"mcp:{name}"].get("status", "unknown"))
    for name in app_names:
        if f"app:{name}" in nodes:
            add_edge(f"capability:{cid}", f"app:{name}", "provided_by_app", nodes[f"app:{name}"].get("status", "unknown"))
    for name in runtime_names:
        if f"runtime:{name}" in nodes:
            add_edge(f"capability:{cid}", f"runtime:{name}", "requires_runtime", nodes[f"runtime:{name}"].get("status", "unknown"))

instagram_source = repo_ids.get("Jakeschincariol--instagram-agent-skill")
if instagram_source:
    add_edge("capability:social_media_marketing", instagram_source, "candidate_skill_source_not_installed", "source_checkout_only")

mcp_dates = [v.get("last_health_check") for v in mcp_catalog.get("hosts", {}).values() if v.get("last_health_check")]
mcp_health_observed = live_mcp.get("observed_on") or (max(mcp_dates) if mcp_dates else "unknown")
add_warning("mcp_health_partial_coverage", "low", "Live MCP check covers Claude and Gemini only", f"Claude and Gemini CLI were checked on {mcp_health_observed}; Antigravity and Codex were not live-checked in this pass.", "registry/live-mcp-health-2026-12-01.json")
if live_server_failures:
    add_warning("mcp_live_failures", "high" if any("codeburn" in x for x in live_server_failures) else "medium", "One or more live MCP servers failed or disconnected", "; ".join(live_server_failures), "claude mcp list; gemini mcp list")
live_auth_plugins = [f"{host}:{name}" for host, data in live_mcp.get("hosts", {}).items() for name, status in data.get("plugins", {}).items() if status == "needs_auth"]
live_auth_connectors = [f"{host}:{x['name']}" for host, data in live_mcp.get("hosts", {}).items() for x in data.get("cloud_connectors", []) if x.get("status") == "needs_auth"]
if live_auth_plugins or live_auth_connectors:
    add_warning("cloud_connector_auth_required", "medium", "Some Claude cloud connectors or plugins need authentication", ", ".join(live_auth_plugins + live_auth_connectors), "registry/live-mcp-health-2026-12-01.json")
if node_mismatch:
    add_warning("node_engine_mismatch", "high", "Agent Control Plane Node runtime is below its declared engine", f"Server runtime {service_version_clean}; package.json requires {node_engine}. Interactive shell Node is {node_shell_version}.", "agent-control-plane/package.json")
if not blender_path:
    add_warning("blender_runtime_missing", "high", "Blender runtime missing", "Blender skills and an MCP registration exist, but the Blender executable is not installed/on PATH.", "runtime inventory")
if skill_audit.get("hashMismatches"):
    add_warning("skill_hash_mismatches", "medium", "Claude skill copies differ from canonical", ", ".join(skill_audit["hashMismatches"]), "registry/skills-audit.json")
if skill_audit.get("claudeMissingNames"):
    add_warning("claude_gsd_gap", "low", "49 portable skills are not in Claude global", "The missing set is GSD-specific; do not bulk-copy without reconciling native GSD wrappers.", "registry/skills-audit.json")
if yaml_audit.get("yamlParseErrors"):
    add_warning("skill_yaml_parse_error", "medium", "Strict skill YAML validation has a failure", "; ".join(str(x) for x in yaml_audit["yamlParseErrors"]), "registry/skill-frontmatter-yaml-validation.json")
base_missing = [n["label"] for n in nodes.values() if n["kind"] == "python_dependency" and n.get("group") == "base" and n.get("status") == "declared_not_installed"]
if base_missing:
    add_warning("missing_base_python_dependencies", "medium", "JARVIS base dependencies are declared but not installed", ", ".join(base_missing), "Jarvis/backend/pyproject.toml and JARVIS venv package inventory")
optional_missing = [n["label"] for n in nodes.values() if n["kind"] == "python_dependency" and n.get("group") == "desktop" and n.get("status") == "declared_not_installed"]
if optional_missing:
    add_warning("optional_desktop_dependencies_missing", "low", "Optional JARVIS desktop/voice extras are not installed", f"{len(optional_missing)} desktop extras are declared but absent; voice and desktop capabilities remain partial.", "Jarvis/backend/pyproject.toml")
conflict_names = [x.get("name", "unknown") for x in skills.get("conflicts", [])]
if conflict_names:
    add_warning("skill_copy_conflicts", "medium", "Skill copies contain intentional or workspace-specific variants", ", ".join(conflict_names), "registry/skills-index.json; preserve these copies until reviewed")
needs_auth = [n["label"] for n in nodes.values() if n["kind"] == "mcp_server" and n.get("status") == "owner_auth_required"]
if needs_auth:
    add_warning("mcp_owner_auth_required", "medium", "Some MCP providers require owner authentication", ", ".join(needs_auth), "registry/mcp-catalog.json")
intermittent_mcps = [n["label"] for n in nodes.values() if n["kind"] == "mcp_server" and n.get("status") == "intermittent"]
if intermittent_mcps:
    add_warning("mcp_intermittent", "medium", "An MCP server is intermittent", ", ".join(intermittent_mcps), "registry/mcp-catalog.json")
unverified_mcps = [n["label"] for n in nodes.values() if n["kind"] == "mcp_server" and n.get("status") == "configured_unverified"]
if unverified_mcps:
    add_warning("mcp_configured_unverified", "low", "MCP registration has not been health-verified", ", ".join(unverified_mcps), "registry/mcp-catalog.json")
add_warning("worker_dispatch_not_implemented", "high", "Cross-runtime dispatch is not implemented", "JARVIS internal delegation must not be described as Claude/Gemini/Antigravity CLI dispatch.", "docs/JARVIS-WORKER-DISPATCH-DESIGN.md")
add_warning("live_skill_activation_pending", "medium", "Filesystem discovery is not live model activation", "Claude and Antigravity live skill activation and guided Gemini activation remain unverified.", "reports/product-build-host-discovery-2026-11-29.md")
add_warning("real_voice_acceptance_pending", "medium", "Real microphone/wake-word acceptance remains", "Synthetic and unit tests do not prove microphone, device permissions or room-noise performance.", "JARVIS voice acceptance")
pip_check = run([str(jarvis_python), "-m", "pip", "check"], timeout=30) if jarvis_python.exists() else "not run"
if "invalid distribution" in pip_check.lower() or "~v-19.0.2" in pip_check:
    add_warning("pip_orphan_dist_info", "low", "Python environment has an orphan dist-info directory", "pip check reports no broken requirements but warns about a leftover ~v-19.0.2.dist-info directory.", "JARVIS venv pip check")

missing_edges = [e for e in edges if e["from"] not in nodes or e["to"] not in nodes]
if missing_edges:
    raise SystemExit(f"Graph contains {len(missing_edges)} edges with missing endpoints")

generated = datetime.now(timezone.utc).isoformat()
kind_counts = dict(Counter(n["kind"] for n in nodes.values()))
relation_counts = dict(Counter(e["relation"] for e in edges))
graph = {
    "schema_version": 1,
    "generated_at_utc": generated,
    "scope": "Local AI engineering and creative-production stack: hosts, skill stores, skills, MCP registrations, capabilities, active applications, direct JARVIS dependencies, project/repository inventory, runtimes and local models.",
    "status_semantics": {
        "verified": "Passed a runtime or integration check with recorded evidence.",
        "configured": "Configuration or registration exists; current runtime health may be stale.",
        "available_unverified": "Relevant skills/tools exist but live model activation or an end-to-end task is not proven.",
        "partial": "Some dependencies are verified; at least one material acceptance gate remains.",
        "missing": "Required executable or provider capability is not present.",
        "version_mismatch": "Installed runtime is below the declared minimum version.",
        "not_implemented": "Designed or discussed, but no implementation is enabled."
    },
    "sources": {
        "skills_index": {"path": str(REG / "skills-index.json"), "generated_at": skills.get("generatedAt"), "skill_files": skills.get("totalSkillFiles"), "unique_names": skills.get("uniqueSkillNames")},
        "skills_audit": {"path": str(REG / "skills-audit.json"), "generated_at": skill_audit.get("generatedAt"), "canonical": skill_audit.get("counts", {}).get("canonical"), "claude": skill_audit.get("counts", {}).get("claude"), "hash_mismatches": skill_audit.get("hashMismatches", [])},
        "mcp_catalog": {"path": str(REG / "mcp-catalog.json"), "last_health_check": mcp_health_observed},
        "live_mcp_health": {"path": str(live_mcp_path), "observed_on": live_mcp.get("observed_on")},
        "repository_catalog": {"path": str(REG / "repository-catalog.json"), "generated_at": repo_catalog.get("generatedAt"), "source_repositories": repo_catalog.get("sourceVaultRepoCount"), "pre_existing_repositories": repo_catalog.get("preExistingRepoCount")},
        "project_registry": {"path": str(PROJECT_REGISTRY), "scanned_at_utc": projects.get("scanned_at_utc"), "project_count": projects.get("project_count")},
        "yaml_validation": {"path": str(yaml_audit_path), "parsed": yaml_audit.get("yamlParsed"), "errors": len(yaml_audit.get("yamlParseErrors", []))},
        "agent_recovery_evidence": {"path": str(recovery_path), "backend_tests": recovery.get("jarvis_backend", {})}
    },
    "stats": {"nodes": len(nodes), "edges": len(edges), "nodes_by_kind": kind_counts, "edges_by_relation": relation_counts, "warnings": len(warnings)},
    "nodes": list(nodes.values()),
    "edges": edges,
    "warnings": warnings
}
GRAPH_JSON.parent.mkdir(parents=True, exist_ok=True)
GRAPH_JSON.write_text(json.dumps(graph, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

mermaid = """flowchart LR
  subgraph Hosts[Agent hosts]
    Claude[Claude Code]
    Gemini[Gemini CLI]
    Anti[Antigravity]
    Codex[Codex]
    ChatGPT[ChatGPT]
  end
  subgraph Skills[Shared skill layer]
    Canonical[436 portable skills]
    ClaudeSkills[387 Claude skills]
    AntiSkills[145 Antigravity global]
    Legacy[28 legacy creative skills]
  end
  subgraph MCP[MCP and tools]
    Browser[Agent Browser]
    Chrome[Chrome DevTools]
    Context7[Context7]
    FFmpegSkill[FFmpeg skill]
    BlenderMCP[Blender MCP]
    Codeburn[Codeburn MCP failed]
    Supabase[Supabase local MCP auth]
    Vercel[Vercel local MCP auth / plugin connected]
  end
  subgraph Runtime[Local runtime]
    Python[Python 3.13.7]
    Node[Node server 22.18 / required 22.21.1]
    Ollama[Ollama local models]
    SQLite[SQLite WAL]
    FFmpeg[FFmpeg 9]
    Blender[Blender 5.3 installed]
  end
  subgraph Apps[Local applications]
    JARVIS[JARVIS]
    ACP[Agent Control Plane]
    EOS[Engineering OS]
    EDIT2[EDIT2]
    Montage[OpenMontage]
  end
  Claude --> ClaudeSkills
  Gemini --> Canonical
  Anti --> AntiSkills
  Anti --> Legacy
  Codex --> Canonical
  ChatGPT --> EOS
  Claude --> Browser
  Gemini --> Browser
  Claude --> Chrome
  Gemini --> Chrome
  Claude --> Context7
  Gemini --> Context7
  Claude --> FFmpegSkill
  Gemini --> FFmpegSkill
  Claude --> BlenderMCP
  Gemini -. disconnected .-> BlenderMCP
  BlenderMCP --> Blender
  Claude -. timeout .-> Codeburn
  Gemini -. disconnected .-> Codeburn
  JARVIS --> Python
  JARVIS --> Ollama
  JARVIS --> SQLite
  ACP --> Node
  ACP --> Ollama
  ACP --> SQLite
  EDIT2 --> FFmpeg
  Montage --> FFmpeg
  EOS --> Canonical
  Node -. version mismatch .-> ACP
  Supabase -. owner auth .-> Gemini
  Vercel -. owner auth .-> Gemini
"""
fence = chr(96) * 3
markdown = [
    "# Dependency and Capability Graph", "",
    f"Generated: {generated}", "",
    "Machine-readable graph of the local AI engineering and creative-production stack. It separates configuration, installation, authentication, runtime verification and end-to-end capability.", "",
    "## Inventory snapshot", "",
    f"- Nodes: **{len(nodes)}**; edges: **{len(edges)}**; warnings: **{len(warnings)}**.",
    f"- Skills: **{skills.get('totalSkillFiles')} files / {skills.get('uniqueSkillNames')} names**; canonical **{skill_audit['counts']['canonical']}**, Claude **{skill_audit['counts']['claude']}**, GSD-only missing from Claude **{len(skill_audit.get('claudeMissingNames', []))}**, hash mismatches **{len(skill_audit.get('hashMismatches', []))}**.",
    f"- MCP servers: **{kind_counts.get('mcp_server', 0)}**; plugins **{kind_counts.get('host_plugin', 0)}**; cloud connectors **{kind_counts.get('cloud_connector', 0)}**; live Claude/Gemini check: **{mcp_health_observed}**.",
    f"- Project registry: **{projects.get('project_count')} projects**; source repository catalog: **{repo_catalog.get('sourceVaultRepoCount')} checkouts + {repo_catalog.get('preExistingRepoCount')} pre-existing repos**.",
    "- Host path verification: 20 selected product skills resolve across portable, Claude, Gemini and Antigravity paths; live model activation remains separate.", "",
    "## Architecture overview", "", fence + "mermaid", mermaid, fence, "",
    "## Highest-priority dependency gaps", "",
    "| Severity | Gap | Impact |", "|---|---|---|"
]
for item in sorted(warnings, key=lambda x: {"high": 0, "medium": 1, "low": 2}.get(x["severity"], 3)):
    markdown.append(f"| {item['severity'].upper()} | {item['title']} | {item['detail']} |")
markdown += [
    "", "## Graph semantics", "",
    "- Nodes are hosts, skill stores, skills, MCP servers, runtimes, applications, projects, repositories, models, data stores, dependencies and capabilities.",
    "- Edges distinguish loads, connects_to, contains, depends_on, requires_runtime, enabled_by_skill, enabled_by_mcp and provided_by_app relationships.",
    "- Status never conflates configured with connected, authenticated, installed or behaviorally verified.",
    "- Project registry entries are inventory metadata; they do not imply that every project is active or production-ready.",
    "- Source-vault repositories are reference checkouts, not installed runtime dependencies.", "",
    "## Refresh", "",
    "Run python scripts/build-dependency-capability-graph.py from the Engineering OS root after refreshing the skill index, skill audit, project registry and MCP catalog.", "",
    "Machine-readable source: registry/dependency-capability-graph.json."
]
GRAPH_MD.parent.mkdir(parents=True, exist_ok=True)
GRAPH_MD.write_text("\n".join(markdown) + "\n", encoding="utf-8")

print(json.dumps({
    "status": "PASS",
    "graph_json": str(GRAPH_JSON),
    "graph_markdown": str(GRAPH_MD),
    "nodes": len(nodes),
    "edges": len(edges),
    "nodes_by_kind": kind_counts,
    "warnings": len(warnings),
    "node_server_runtime": node_service_version,
    "node_requirement": node_engine,
    "python_runtime": jarvis_python_output,
    "skills": [skills.get("totalSkillFiles"), skills.get("uniqueSkillNames")],
    "projects": projects.get("project_count")
}, indent=2))
