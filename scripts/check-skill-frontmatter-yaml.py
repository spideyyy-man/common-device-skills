from pathlib import Path
import re, json, yaml
from datetime import datetime
base=Path(r"D:\spideyy\_engineering-os")
root=Path(r"C:\Users\GOD\.agents\skills")
errors=[]; over=[]; parsed=0; total=0
for d in sorted(root.iterdir(),key=lambda p:p.name.lower()):
    f=d/"SKILL.md"
    if not d.is_dir() or not f.is_file(): continue
    total+=1
    raw=f.read_text(encoding="utf-8-sig",errors="replace")
    m=re.search(r"(?ms)^---\s*\r?\n(.*?)\r?\n---",raw)
    if not m:
        errors.append({"skill":d.name,"error":"missing frontmatter delimiters"})
        continue
    fm=m.group(1)
    dm=re.search(r"(?m)^description:\s*(.*)$",fm)
    raw_desc=""
    if dm:
        val=dm.group(1).strip()
        if val in ("|","|-","|+",">",">-",">+"):
            parts=[]
            for line in fm[dm.end():].splitlines():
                if line.strip() and not line[0].isspace(): break
                if line.strip(): parts.append(line.strip())
            raw_desc=" ".join(parts)
        else:
            raw_desc=val.strip("\"'")
    if len(raw_desc)>1024:
        over.append({"skill":d.name,"rawDescriptionLength":len(raw_desc)})
    try:
        meta=yaml.safe_load(fm) or {}
        parsed+=1
        if not meta.get("name") or not isinstance(meta.get("description"),str):
            errors.append({"skill":d.name,"error":"missing name or string description"})
    except Exception as e:
        errors.append({"skill":d.name,"error":str(e).splitlines()[0][:300]})
result={
 "generatedAt":datetime.now().astimezone().isoformat(),
 "root":str(root),
 "totalSkillFiles":total,
 "yamlParsed":parsed,
 "yamlParseErrors":errors,
 "rawDescriptionsOver1024":over,
 "note":"PyYAML safe_load validates YAML frontmatter. This is stricter than presence-only regex inventory. No skill files are changed."
}
out=base/"registry"/"skill-frontmatter-yaml-validation.json"
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=[
 "# Skill Frontmatter YAML Validation",
 "",
 f"Generated: {result['generatedAt']}",
 "",
 f"- Canonical SKILL.md files: {total}",
 f"- YAML frontmatter parsed: {parsed}",
 f"- YAML parse/metadata errors: {len(errors)}",
 f"- Raw descriptions over 1,024 characters: {len(over)}",
 "",
 "## YAML parse errors",
 ""
]
for e in errors: lines.append(f"- {e['skill']}: {e['error']}")
lines += ["","## Over-limit raw descriptions",""]
for e in over: lines.append(f"- {e['skill']}: {e['rawDescriptionLength']} characters")
lines += ["","No installed skill files were modified."]
(base/"registry"/"skill-frontmatter-yaml-validation.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(f"YAML parsed={parsed}; parse errors={len(errors)}; raw descriptions >1024={len(over)}")
for e in errors: print(e["skill"]+": "+e["error"])
for e in over: print("OVERLIMIT",e)
