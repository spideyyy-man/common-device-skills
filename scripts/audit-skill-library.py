from pathlib import Path
import hashlib, json, re
from datetime import datetime

BASE = Path(r"D:\spideyy\_engineering-os")
CANONICAL = Path(r"C:\Users\GOD\.agents\skills")
CLAUDE = Path(r"C:\Users\GOD\.claude\skills")
INDEX = BASE / "registry" / "skills-index.json"

def scan(root, host):
    records = []
    if not root.is_dir():
        return records
    for folder in sorted(root.iterdir(), key=lambda p: p.name.lower()):
        if not folder.is_dir():
            continue
        sf = folder / "SKILL.md"
        if not sf.is_file():
            continue
        data = sf.read_bytes()
        raw = data.decode("utf-8-sig", errors="replace")
        m = re.search(r"(?ms)^---\s*\r?\n(.*?)\r?\n---", raw)
        fm = m.group(1) if m else ""
        nm = re.search(r"(?m)^name:\s*['" + '"' + r"]?([^\r\n'" + '"' + r"]+)", fm)
        name = nm.group(1).strip() if nm else None
        dm = re.search(r"(?m)^description:\s*(.*)$", fm)
        desc = None
        if dm:
            v = dm.group(1).strip()
            if v in ("|", "|-", "|+", ">", ">-", ">+"):
                parts = []
                for line in fm[dm.end():].splitlines():
                    if line.strip() and not line[0].isspace():
                        break
                    if line.strip():
                        parts.append(line.strip())
                desc = " ".join(parts).strip()
            else:
                desc = v.strip("\"'").strip()
        lines = len(raw.splitlines())
        records.append({
            "host": host, "folder": folder.name, "name": name, "description": desc,
            "path": str(sf), "sha256": hashlib.sha256(data).hexdigest().upper(),
            "lines": lines, "frontmatterValid": bool(name and desc),
            "nameMatchesFolder": bool(name and name == folder.name),
            "descriptionLength": len(desc or ""),
        })
    return records

shared = scan(CANONICAL, "shared")
claude = scan(CLAUDE, "claude")
shared_by = {x["name"]: x for x in shared if x["name"]}
claude_by = {x["name"]: x for x in claude if x["name"]}
names = sorted(shared_by)
missing_claude = [n for n in names if n not in claude_by]
missing_shared = sorted(n for n in claude_by if n not in shared_by)
hash_mismatches = sorted(n for n in names if n in claude_by and shared_by[n]["sha256"] != claude_by[n]["sha256"])
hash_groups = {}
for item in shared:
    hash_groups.setdefault(item["sha256"], []).append(item["folder"])
duplicates = [{"count": len(v), "skills": v} for v in hash_groups.values() if len(v) > 1]
patterns = {
 "backend_api": r"backend|api|fullstack|postgres|neon|database|sql|supabase|fastapi|express",
 "architecture_reliability": r"architecture|system|production|observability|performance|debug|troubleshoot",
 "testing_quality": r"test|qa|review|verification|debug|code-review|security",
 "frontend_design": r"frontend|design|ui|ux|shadcn|react|accessibility|a11y|web-design",
 "ai_agents": r"agent|mcp|rag|llm|memory|openjarvis|planning-with-files",
 "three_d": r"blender|three|3d|webgl|babylon|godot|unity|unreal|sculpt|rig|texture|render",
 "dev_workflow": r"git|worktree|plan|writing-plans|dispatching|subagent|skill-creator|writing-skills",
}
categories = {k: sorted(x["name"] for x in shared if x["name"] and re.search(p, x["name"], re.I)) for k,p in patterns.items()}
try:
    idx = json.loads(INDEX.read_text(encoding="utf-8-sig"))
except Exception:
    idx = {}
result = {
 "generatedAt": datetime.now().astimezone().isoformat(),
 "counts": {
   "canonical": len(shared), "claude": len(claude), "uniqueCanonicalNames": len(names),
   "indexSkillFiles": idx.get("totalSkillFiles"), "indexUniqueNames": idx.get("uniqueSkillNames"),
 },
 "frontmatterInvalid": [{"folder":x["folder"],"path":x["path"]} for x in shared if not x["frontmatterValid"]],
 "folderNameMismatches": [{"folder":x["folder"],"name":x["name"],"path":x["path"]} for x in shared if not x["nameMatchesFolder"]],
 "descriptionOver1024": [{"folder":x["folder"],"descriptionLength":x["descriptionLength"]} for x in shared if x["descriptionLength"] > 1024],
 "claudeMissingNames": missing_claude, "sharedMissingNames": missing_shared,
 "hashMismatches": hash_mismatches, "duplicateContentGroups": duplicates,
 "categories": categories,
 "sampleInventory": [{"name":x["name"],"description":x["description"],"lines":x["lines"],"sha256":x["sha256"]} for x in shared],
}
(BASE/"registry"/"skills-audit.json").write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
c = result["counts"]
md = [
 "# Skill Library Audit", "", f"Generated: {result['generatedAt']}", "", "## Counts", "",
 "| Metric | Count |", "|---|---:|",
 f"| Canonical skills | {c['canonical']} |", f"| Claude skills | {c['claude']} |",
 f"| Unique canonical names | {c['uniqueCanonicalNames']} |",
 f"| Live index skill files | {c['indexSkillFiles']} |", f"| Live index unique names | {c['indexUniqueNames']} |",
 "", "## Integrity", "", "| Check | Count |", "|---|---:|",
 f"| Invalid/missing frontmatter | {len(result['frontmatterInvalid'])} |",
 f"| Folder/name mismatches | {len(result['folderNameMismatches'])} |",
 f"| Descriptions over 1024 chars | {len(result['descriptionOver1024'])} |",
 f"| Missing in Claude | {len(missing_claude)} |", f"| Extra in Claude | {len(missing_shared)} |",
 f"| Content hash mismatches | {len(hash_mismatches)} |",
 f"| Exact duplicate content groups in canonical root | {len(duplicates)} |", "", "## Skill groups", ""
]
for key, vals in categories.items():
    md += [f"### {key} ({len(vals)})", "", ", ".join(vals), ""]
md += ["## Findings requiring review", "",
       "This audit reads installed skill files and updates only the Engineering OS registry reports. It does not modify, move, delete, install or synchronize any skill."]
(BASE/"registry"/"skills-audit.md").write_text("\n".join(md)+"\n", encoding="utf-8")
print(f"Canonical={len(shared)}; Claude={len(claude)}; unique={len(names)}")
print(f"Invalid frontmatter={len(result['frontmatterInvalid'])}; folder mismatch={len(result['folderNameMismatches'])}; descriptions >1024={len(result['descriptionOver1024'])}")
print(f"Claude missing={len(missing_claude)}; extra={len(missing_shared)}; hash mismatches={len(hash_mismatches)}; duplicate hash groups={len(duplicates)}")
print(f"Live index files={c['indexSkillFiles']}; unique names={c['indexUniqueNames']}")
