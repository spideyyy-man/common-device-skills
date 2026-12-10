from pathlib import Path

marker = "## Spideyy Shared Engineering Resource Layer"
section = r"""
## Spideyy Shared Engineering Resource Layer

Use the device-wide resource registry when a task needs specialist capability or a reusable engineering resource.

- Canonical portable Agent Skills source: C:\Users\GOD\.agents\skills.
- Claude Code native skill mirror: C:\Users\GOD\.claude\skills.
- Skill/resource index: D:\spideyy\_engineering-os\registry\skills-index.json.
- Upstream repository source vault: D:\spideyy\_engineering-os\repos.
- Setup rules and agent compatibility: D:\spideyy\_engineering-os\README.md and docs.
- For ChatGPT, the bridge is on-demand file/device retrieval only; do not claim ChatGPT Go automatically loads local skills or registers local MCP servers.

Before using a skill, select the most relevant one and read its SKILL.md; then load its referenced documents/scripts only as required. Do not dump all skills into context. For a skill with scripts, verify those files exist in the canonical skill folder before claiming the workflow is executable.

Do not overwrite or uninstall a shared skill based only on matching names. Compare versions/hashes, preserve local variants, back up before updates, and keep project dependencies project-local. Treat cloned repositories as source/reference copies unless their entry in the resource registry says they have been installed and verified.

Important local integrations:
- agent-browser is installed and has a working system-Chrome fallback.
- ffmpeg-skill is installed with its complete scripts, templates, references and local MCP server.
- Blender MCP is local-only (127.0.0.1) with BLENDER_MCP_SAFE_MODE=1; Blender 5.3 must be running for scene tools to work.
- OpenJarvis is installed in D:\spideyy\_engineering-os\runtime\openjarvis-venv; invoke jarvis from a new terminal after PATH refresh.

Keep project boundaries, credentials, local settings, and existing workflows intact. Do not run unfamiliar scripts or import offensive testing skills globally.
"""
targets = [
    Path(r"C:\Users\GOD\.gemini\GEMINI.md"),
    Path(r"D:\spideyy\CLAUDE.md"),
]
for path in targets:
    text = path.read_text(encoding="utf-8-sig")
    if marker in text:
        print(f"SKIP already present: {path}")
        continue
    with path.open("a", encoding="utf-8", newline="\n") as f:
        f.write("\n\n" + section.strip() + "\n")
    print(f"UPDATED {path}")
