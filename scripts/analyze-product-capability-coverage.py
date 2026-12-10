import json
from pathlib import Path

p = Path(r"D:\spideyy\_engineering-os\registry\skills-index.json")
data = json.loads(p.read_text(encoding="utf-8"))
groups = {
    "product": ["product", "prd", "requirements", "user-story", "discovery", "planning"],
    "design": ["design", "ui-ux", "figma", "frontend", "impeccable", "taste"],
    "3d_web": ["three", "threejs", "react-three", "webgl", "gltf", "3d", "shader"],
    "frontend": ["react", "next", "typescript", "shadcn", "tailwind", "component"],
    "backend_data": ["supabase", "postgres", "database", "backend", "api", "sql", "prisma"],
    "domain": ["finance", "budget", "task", "project-management", "accounting", "workflow"],
    "quality": ["playwright", "testing", "test", "accessibility", "a11y", "lighthouse", "performance", "browser"],
    "security_ops": ["security", "owasp", "observability", "sentry", "opentelemetry", "deployment", "vercel", "monitoring"],
}
for group, terms in groups.items():
    print("\n## " + group)
    matches = []
    for item in data.get("skills", []):
        name = item.get("name", "")
        desc = item.get("description", "")
        text = (name + " " + desc).lower()
        if any(term in text for term in terms):
            matches.append(name)
    print(", ".join(sorted(set(matches))) if matches else "(no matching indexed skills)")
