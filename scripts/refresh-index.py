from pathlib import Path
import hashlib, json, re
from datetime import datetime, timezone, timedelta

roots = [
    ("shared", Path(r"C:\Users\GOD\.agents\skills")),
    ("claude", Path(r"C:\Users\GOD\.claude\skills")),
    ("gemini", Path(r"C:\Users\GOD\.gemini\skills")),
    ("workspace-claude", Path(r"D:\spideyy\.claude\skills")),
    ("workspace-agents", Path(r"D:\spideyy\.agents\skills")),
]
items = []
for agent, root in roots:
    if not root.is_dir():
        continue
    for folder in sorted(root.iterdir(), key=lambda p: p.name.lower()):
        if not folder.is_dir() or re.search(r"(?i)(backup|archive)", folder.name):
            continue
        skill_file = folder / "SKILL.md"
        if not skill_file.is_file():
            continue
        raw_bytes = skill_file.read_bytes()
        raw = raw_bytes.decode("utf-8-sig", errors="replace")
        fm_match = re.search(r"(?ms)^---\s*\r?\n(.*?)\r?\n---", raw)
        fm = fm_match.group(1) if fm_match else ""
        name_match = re.search(r"(?m)^name:\s*(.*?)\s*$", fm)
        name = name_match.group(1).strip().strip("\"'") if name_match else folder.name
        desc_match = re.search(r"(?m)^description:\s*(.*)$", fm)
        description = ""
        if desc_match:
            value = desc_match.group(1).strip()
            if value in ("|", "|-", "|+", ">", ">-", ">+"):
                tail = fm[desc_match.end():]
                lines = []
                for line in tail.splitlines():
                    if line.strip() and not line[0].isspace():
                        break
                    if line.strip():
                        lines.append(line.strip())
                description = " ".join(lines).strip()
            else:
                description = value.strip("\"'").strip()
        if len(description) > 700:
            description = description[:700]
        items.append({
            "name": name,
            "folder": folder.name,
            "agentLocation": agent,
            "path": str(folder),
            "skillFile": str(skill_file),
            "sha256": hashlib.sha256(raw_bytes).hexdigest().upper(),
            "description": description,
        })

groups = {}
for item in items:
    groups.setdefault(item["name"], []).append(item)
skills = []
for name in sorted(groups, key=str.lower):
    group = groups[name]
    skills.append({
        "name": name,
        "description": next((x["description"] for x in group if x["description"]), ""),
        "locations": [
            {"agent": x["agentLocation"], "path": x["path"], "sha256": x["sha256"]}
            for x in group
        ],
        "identicalCopies": len({x["sha256"] for x in group}) <= 1,
        "copyCount": len(group),
    })
now = datetime.now().astimezone().isoformat(timespec="microseconds")
out = {
    "generatedAt": now,
    "canonicalDirectory": r"C:\Users\GOD\.agents\skills",
    "claudeDirectory": r"C:\Users\GOD\.claude\skills",
    "geminiDirectory": r"C:\Users\GOD\.agents\skills",
    "chatgptAccess": "on-demand through connected device/files; not native auto-discovery",
    "totalSkillFiles": len(items),
    "uniqueSkillNames": len(skills),
    "conflicts": [x for x in skills if not x["identicalCopies"]],
    "skills": skills,
}
target = Path(r"D:\spideyy\_engineering-os\registry\skills-index.json")
target.parent.mkdir(parents=True, exist_ok=True)
tmp = target.with_suffix(".json.tmp")
tmp.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
tmp.replace(target)
print(f"Indexed {len(items)} SKILL.md files across {len(skills)} unique names; {len(out['conflicts'])} conflicting names.")
print(f"Output: {target}")
