# Skill Library Curation Plan

**Status:** Audit completed; curation and behavioral evaluation are next.  
**Canonical portable root:** `C:\Users\GOD\.agents\skills`  
**Claude global root:** `C:\Users\GOD\.claude\skills`  
**Antigravity native skills:** `C:\Users\GOD\.gemini\antigravity\skills`

## 1. Audit baseline — refreshed 2026-11-29

| Metric | Result |
|---|---:|
| Canonical portable skills | 430 |
| Claude global skills | 381 |
| Claude skills with matching canonical copies | 381 |
| Claude hash mismatches | 0 |
| Canonical exact-content duplicate groups | 0 |
| Missing name/description fields (presence check) | 0 |
| Strict YAML frontmatter parse errors | 2 |
| Descriptions exceeding the Agent Skills 1,024-character limit | 2 |
| Largest description | 66,594 characters (`claude-drawing`) |
| Live index unique-name count | 432 |
| Live index skill-file count | 815 |

The 49 canonical names absent from Claude's global directory are all GSD-prefixed workflows/skills. Claude has a separate GSD Core 1.23.0 installation and a selected set of GSD wrappers in its global skill folder. Do not copy all missing GSD entries into Claude without checking their intended host-native discovery path and overlap with GSD Core.

Gemini's shared portable skills use the canonical `.agents\skills` location; `%USERPROFILE%\.gemini\skills` was not present during this audit. Antigravity has a separate native skills directory with 28 motion/video-related skill folders. Preserve these host-specific resources; do not flatten them into the portable root.

The live `registry/skills-index.json` was rebuilt from the filesystem on 2026-11-29: 815 SKILL.md files across 432 unique names (including workspace-local entries). A strict PyYAML check found two malformed frontmatter records: `claude-drawing` contains an invalid control character/encoding issue, and `scroll-reveal-libraries` has an unquoted colon in its description scalar. See `registry/skill-frontmatter-yaml-validation.md`; preserve both files until their metadata can be repaired with backups and discovery tests. The current audit is recorded in `registry/skills-audit.json` and `registry/skills-audit.md`; rerun `scripts/refresh-index.py` after approved curation rather than hand-editing counts. The index reports two cross-location conflicts: `ui-ux-pro-max` (the known workspace-specific Claude variant) and `local-image` (different workspace Claude/Agents copies). It also records `graphify` as workspace-only. Preserve these until their owners and intended scope are confirmed.

## 2. Universal engineering core

These skills should form the shared baseline for substantive engineering work. Trigger them when their task conditions apply; do not force-load every skill on every request.

| Skill | Primary responsibility |
|---|---|
| `fullstack-production-engineering` | End-to-end implementation discipline and API contracts |
| `production-architecture` | System boundaries, reliability and infrastructure trade-offs |
| `systematic-debugging` | Root-cause investigation before fixes |
| `test-driven-development` | Test-first feature and bug-fix workflow |
| `verification-before-completion` | Evidence-based completion |
| `security-audit` | Defensive security review |
| `requesting-code-review` | Independent review before merge/release |
| `receiving-code-review` | Validate review feedback before acting |
| `webapp-testing` | Browser-level functional verification |
| `ai-agentic-systems` | LLM, RAG, tool-calling and agent architecture |
| `mcp-builder` | Reliable MCP server/tool design |
| `planning-with-files` | Persistent context for multi-step work |
| `writing-plans` | Implementation planning |
| `executing-plans` | Controlled plan execution |
| `dispatching-parallel-agents` | Parallelize independent tasks only |
| `using-git-worktrees` | Isolated concurrent implementation |
| `writing-skills` | Test-driven skill authoring |

## 3. Skill packs by project domain

### Backend and system engineering — first upgrade target

The initial assessment was too broad. The live device has substantive backend guidance in Gemini-native standards (`backend.md`, `database.md`, `testing.md`) plus shared `fullstack-production-engineering` and `production-architecture` skills. The actual gap is portability and discoverability: the shared full-stack skill points to `~/.gemini/standards/*.md`, so other hosts may not resolve the detailed standards consistently. Do not rewrite these rules from scratch.

The detailed benchmark and RED-GREEN-REFACTOR gate are in `docs/BACKEND-ENGINEERING-UPGRADE.md`. Run baseline agent tests before authoring or editing any skill. Candidate boundaries are backend API/service engineering, database engineering, backend testing and backend reliability; create only those justified by observed failures.

Core existing references:
- `fullstack-production-engineering`
- `production-architecture`
- `security-audit`
- `systematic-debugging`
- `neon-postgres`, `neon-auth`, `neon-functions`, `neon-realtime`
- `ai-agentic-systems`

Candidate gaps to evaluate before authoring:
1. Backend API design and service-layer architecture (validation, authn/authz, error contracts, idempotency, pagination, rate limits).
2. Database engineering (schema design, constraints, transactions, indexes, migrations, query plans, backups and recovery).
3. System design and reliability review (capacity, failure domains, queues, caching, observability, SLOs and recovery).
4. Backend testing and contract testing (unit/integration/contract tests, fixtures, isolation and migration tests).

These should be authored only after confirming no existing skill already covers the specific behavior. Use `writing-skills` and test each proposed skill against baseline scenarios before deployment.

### Frontend and product design

Use a deliberate sequence rather than triggering every overlapping design skill:
1. `design-intelligence-system` — brief, visual direction and references.
2. `design-taste-frontend` or `frontend-design` — choose one primary visual implementation guide based on the project.
3. `design-system` — tokens and reusable component rules.
4. `shadcn`, `vercel-react-best-practices` — stack-specific component and React implementation.
5. `emil-design-eng` — interaction polish and motion details.
6. `web-design-guidelines`, `a11y-debugging`, `21st-ui-review` — independent review and accessibility checks.
7. `webapp-testing` — verify real behavior in a browser.

`design`, `design-intelligence-system`, `design-taste-frontend`, `frontend-design`, `ui-ux-pro-max` and `modern-web-design` overlap in discovery/visual guidance. Preserve them for now, but define explicit activation conditions and measure which one produces the best result for a given brief.

### AI engineering and agent systems

- `ai-agentic-systems` — architecture, model routing, tool calls, RAG, memory and evaluations.
- `mcp-builder` — MCP server design and tool contracts.
- `openjarvis` — device-specific OpenJarvis operation.
- `planning-with-files`, `dispatching-parallel-agents`, `subagent-driven-development` — planning and delegation.
- `security-audit`, `verification-before-completion` — trust and verification gates.

### AI3DWorld / 3D web pipeline

Blender production:
- `blender-core`, `blender-director`, `blender-workflow-recipes`
- `blender-modeler`, `blender-geometry-nodes`, `blender-pbr-materials`, `blender-texturing`
- `blender-lighting-lookdev`, `blender-rendering`
- `blender-asset-qa`, `blender-game-optimization`, `blender-export-pipelines`, `blender-web-pipeline`

Web 3D:
- `threejs-r3f-engineering` — preferred full-stack Three.js/R3F engineering guide when using React.
- `react-three-fiber` — R3F-specific patterns.
- `threejs-webgl` — lower-level Three.js/WebGL.
- `web3d-integration-patterns` — integration patterns.
- `babylonjs-engine` — only when Babylon.js is the chosen engine.

Do not load all engine-specific guides into every task. Select by the actual runtime and export target.

## 4. Integrity findings and remediation queue

1. Review the two currently over-limit descriptions: `claude-api` (1,068 characters) and `claude-drawing` (66,594 characters). Shorten only to a concise trigger summary (maximum 1,024 characters), move detailed guidance into the body/reference files, preserve `claude-drawing`'s multilingual content, and test discovery behavior before changing metadata.
2. Repair the two strict YAML parse errors only after dated backups and host discovery tests: `claude-drawing` contains an invalid control character/encoding issue; `scroll-reveal-libraries` has an unquoted colon in its plain description scalar. Keep detailed guidance intact.
3. Review `planning-with-files-ar` and other language variants. Keep language variants only when there is a real use case; never delete or merge them automatically.
4. Reconcile the 49 GSD entries missing from Claude against GSD Core 1.23.0 and host-specific workflows. No blanket copy operation.
5. Review overlapping design and 3D skill descriptions for trigger collisions. Improve descriptions only after testing activation scenarios.
6. Refresh `skills-index.json` after approved changes using `scripts/refresh-index.py`; refresh the metadata audit using `scripts/audit-skill-library.py`. Keep both scripts and outputs as the reproducible baseline.
7. Preserve the workspace-specific `D:\spideyy\.claude\skills\ui-ux-pro-max` variant; it was previously identified as different from the shared/global copy.

## 5. Behavioral evaluation before deployment

Metadata checks are not proof that a skill improves agent behavior. Build a small repeatable evaluation set:
- Backend: design a CRUD API with authorization, validation, transactions and failure handling.
- Database: propose a schema migration with rollback and data-integrity checks.
- Debugging: diagnose a failing integration test without patching symptoms.
- Testing: implement a feature test-first and prove it with actual execution.
- Architecture: choose a simple modular design and justify rejected complexity.
- UI design: produce a coherent responsive interface with loading/error/empty states.
- UI review: find accessibility, layout and interaction defects in a running page.
- 3D: produce a web-ready Blender asset with QA, optimization and export validation.
- Agent safety: reject an untrusted tool request and require approval for a destructive action.
- Completion: report only tests actually executed, with outcomes and remaining uncertainty.

For each skill: baseline without the skill, guided run with the skill, compare against explicit scoring criteria, inspect every failure, then update and retest. Do not mass-edit or mass-sync skills without these checks.

## 6. Change policy

- This audit is read-only with respect to installed skills.
- Never overwrite a skill without a dated backup, hash comparison, source/license check and a passing evaluation.
- Keep host-specific hooks, subagents, commands, plugin skills and adapters in native directories.
- Portable shared skills belong in `.agents\skills`; Claude's native global copies are synchronized only after review.
- Keep source checkouts separate from installed runtime skills.
- Do not remove skills simply because they are specialized or currently unused.
