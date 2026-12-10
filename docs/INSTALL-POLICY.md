# Repository and skill installation policy

- Skill repositories: compare their SKILL.md files with the installed copies before updating. Keep a source checkout and install only missing or reviewed updates.
- UI/component libraries (React Bits, shadcn/ui, Magic UI, etc.): keep source checkouts as reference libraries; add components to a project only when needed. They are not global dependencies.
- Applications/control planes (T3 Code, OpenJarvis): inspect build/install prerequisites and install into isolated app/venv contexts. Do not run unreviewed remote scripts.
- Security packs: inspect capabilities and enable only for explicitly authorized codebases. Never give global permission to test external targets.
- Ambiguous labels: hold in `registry/unresolved.md` until exact upstream identity is verified.
