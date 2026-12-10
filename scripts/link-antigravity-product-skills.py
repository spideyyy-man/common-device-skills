from pathlib import Path
import json, subprocess, sys

source_root = Path(r"C:\Users\GOD\.agents\skills")
target_root = Path(r"C:\Users\GOD\.gemini\config\skills")
names = [
    "ui-ux-pro-max", "design-taste-frontend", "impeccable", "frontend-design",
    "fullstack-production-engineering", "production-architecture",
    "react-three-fiber", "threejs-r3f-engineering", "threejs-webgl",
    "web3d-integration-patterns", "blender-web-pipeline", "blender-export-pipelines",
    "webapp-testing", "agent-browser", "chrome-devtools", "a11y-debugging",
    "vercel-react-best-practices", "shadcn",
]
created, existing, missing, failed = [], [], [], []
for name in names:
    src = source_root / name
    dst = target_root / name
    if not (src / "SKILL.md").is_file():
        missing.append(name)
        continue
    if dst.exists() or dst.is_symlink():
        existing.append(name)
        continue
    cmd = f'mklink /J "{dst}" "{src}"'
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode == 0 and (dst / "SKILL.md").is_file():
        created.append(name)
    else:
        failed.append({"name": name, "returncode": p.returncode, "stdout": p.stdout[-500:], "stderr": p.stderr[-500:]})
manifest = {
    "date": "2026-11-29",
    "source_root": str(source_root),
    "target_root": str(target_root),
    "link_type": "Windows directory junction; no skill content copied or modified",
    "created": created,
    "already_present_not_overwritten": existing,
    "missing_source": missing,
    "failed": failed,
}
out = Path(r"D:\spideyy\_engineering-os\registry\antigravity-product-skill-links.json")
out.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
print(json.dumps(manifest, indent=2))
sys.exit(1 if missing or failed else 0)
