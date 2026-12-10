# Spideyy Engineering OS — Resource Layer

This directory is the device-level shared engineering standards, workflow, skills and source registry.

## Architecture
- JARVIS is the central local orchestrator.
- Claude Code, Gemini CLI, Antigravity and Codex are specialist worker runtimes.
- This Engineering OS is the shared standards, templates, activation policy and source vault.
- Agent Control Plane tracks task lifecycle metadata; it is not another orchestrator.
- Source checkouts under `repos\` are references, not installed runtime dependencies.

## Skill locations
- Canonical portable skills: `C:\Users\GOD\.agents\skills`.
- Claude global skills: `C:\Users\GOD\.claude\skills`.
- Gemini uses the portable root plus native standards in `C:\Users\GOD\.gemini\standards`.
- Antigravity current global skills: `C:\Users\GOD\.gemini\config\skills` (curated junctions to the canonical root); legacy native motion/video skills remain under `C:\Users\GOD\.gemini\antigravity\skills`.
- Project-local skills and instructions remain project-scoped.
- ChatGPT accesses local resources on demand through connected device/files workflows; it does not automatically import all local skills/MCPs.

## Operating rules
1. Read project instructions and inspect Git state before edits.
2. Preserve dirty work and active worker ownership.
3. Never replace installed skills without backup, comparison and evaluation.
4. Never install project dependencies globally.
5. Keep credentials out of this directory and its reports.
6. Every resource must have source/provenance, license status, compatibility notes and local path where applicable.
7. Do not confuse source checkout with installed capability.
8. Require approval for destructive, privileged or externally visible side effects.
9. Report evidence honestly; distinguish PASS, FAIL, BLOCKED and NOT RUN.

## Start here
- Constitution: `constitution/ENGINEERING-CONSTITUTION.md`
- Agent contract: `constitution/AGENT-OPERATING-CONTRACT.md`
- Phase tracker: `docs/PHASE-1-4-TRACKER.md`
- Standards: `standards/`
- Workflows: `workflows/`
- Templates: `templates/`
- Resource index: `catalogs/engineering-resource-index.md`
- Skill activation matrix: `catalogs/skill-host-activation-matrix.md`
- Agent capability map: `catalogs/agent-capability-map.md`
- Dependency/capability graph: `catalogs/dependency-capability-graph.md` (machine graph: `registry/dependency-capability-graph.json`)

## Existing inventories and plans
- Backend evaluation: `docs/BACKEND-ENGINEERING-UPGRADE.md` and `benchmarks/backend-baseline/README.md`.
- Skill curation: `docs/SKILL-LIBRARY-CURATION-PLAN.md`.
- Skill audit: `registry/skills-audit.md` and JSON (`scripts/audit-skill-library.py`); strict YAML check: `registry/skill-frontmatter-yaml-validation.md` (`scripts/check-skill-frontmatter-yaml.py`); generated index: `registry/skills-index.json` (`scripts/refresh-index.py`).
- MCP inventory: `registry/mcp-catalog.json`; live Claude/Gemini check: `registry/live-mcp-health-2026-12-01.json`.
- Dependency/capability graph: `catalogs/dependency-capability-graph.md` and `registry/dependency-capability-graph.json`.
- Repository provenance: `registry/repository-catalog.md` and JSON.
- Existing quality playbook/gate: `docs/ENGINEERING-QUALITY-PLAYBOOK.md`, `docs/PROJECT-QUALITY-GATE.md`.
- Static validation: `scripts/validate-engineering-os.py`; latest report: `reports/engineering-os-static-validation-2026-12-01.md`.

## Phases 1–4 status
Portable standards, workflows, catalogs and templates have been added. Behavioral benchmarks and cross-host activation checks remain gated on an idle machine and baseline evidence. No installed skills or JARVIS core files were changed. See the phase tracker for exact status.


## Product build capability layer
- Product build platform: docs/PRODUCT-BUILD-PLATFORM.md.
- Capability packs: capability-packs/README.md.
- Skill routing: catalogs/product-build-capability-matrix.md.
- New standards: product discovery, full-stack product delivery, immersive 3D web and product quality gates under standards/.
- New workflows: idea-to-product, immersive-3d-build and business-application-build under workflows/.
- Product templates: product requirements brief, domain model and design review scorecard under templates/.
- Evaluation: evals/product-build-evaluation-plan.md.
- Official research sources: reports/product-build-research-sources.md.
- These additions route existing skills; they do not install or synchronize skills. Cross-host activation and full product challenges remain NOT RUN until memory and ownership preconditions are safe.

- Product-build and dependency validation: reports/engineering-os-static-validation-2026-12-01.md.


## Host discovery and Antigravity skill routing
- Host discovery results: reports/product-build-host-discovery-2026-11-29.md; live MCP/runtime update: reports/engineering-os-static-validation-2026-12-01.md.
- Host path checker: scripts/check-host-skill-paths.py.
- Antigravity selected product skill junctions: registry/antigravity-product-skill-links.json; 19 links point to the canonical portable root, without copying or modifying skill content; 145 global manifests are present.
- Antigravity current global skills path: C:\Users\GOD\.gemini\config\skills. Legacy motion/video skills remain preserved under C:\Users\GOD\.gemini\antigravity\skills.
- Gemini CLI discovery is verified; live model activation in Claude and Antigravity remains NOT RUN. Gemini skill activation also remains NOT RUN.


## JARVIS external worker dispatch design
- Design proposal: docs/JARVIS-WORKER-DISPATCH-DESIGN.md.
- Test plan: evals/jarvis-worker-dispatch-test-plan.md.
- This is design-only. JARVIS internal specialist delegation exists; external CLI dispatch is not implemented. JARVIS core remains untouched until active work finishes and the user approves the first isolated rollout stage.
