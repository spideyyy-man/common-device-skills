from pathlib import Path

home = Path.home()
roots = {
    "portable_canonical": home / ".agents" / "skills",
    "claude_global": home / ".claude" / "skills",
    "gemini_cli_user_alias": home / ".agents" / "skills",
    "antigravity_current_global": home / ".gemini" / "config" / "skills",
    "antigravity_legacy_app": home / ".gemini" / "antigravity" / "skills",
    "antigravity_cli_legacy": home / ".gemini" / "antigravity-cli" / "skills",
}
targets = [
    "ui-ux-pro-max", "design-taste-frontend", "impeccable", "frontend-design",
    "fullstack-production-engineering", "production-architecture",
    "react-three-fiber", "threejs-r3f-engineering", "threejs-webgl",
    "web3d-integration-patterns", "blender-web-pipeline", "blender-export-pipelines",
    "webapp-testing", "agent-browser", "chrome-devtools", "a11y-debugging",
    "security-audit", "neon-postgres", "vercel-react-best-practices", "shadcn",
]
print("ROOTS")
for host, root in roots.items():
    dirs = [p for p in root.iterdir() if p.is_dir()] if root.is_dir() else []
    manifests = sum((p / "SKILL.md").is_file() for p in dirs)
    junctions = sum(p.is_symlink() for p in dirs)
    print(f"{host}: exists={root.is_dir()} dirs={len(dirs)} manifests={manifests} symlink_dirs={junctions}")
print("\nTARGET MATRIX")
for name in targets:
    vals = []
    for host, root in roots.items():
        p = root / name / "SKILL.md"
        vals.append(f"{host}={'Y' if p.is_file() else '-'}")
    print(name + ": " + " ".join(vals))
