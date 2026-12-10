# Product Build Capability Evaluation Plan

## Purpose
Prove that each host can discover the right skills, follow the shared workflow, build a functioning product and provide credible evidence. Static files and skill counts do not prove capability.

## Safety preconditions
- Run only when the device has adequate free memory and no user-owned long-running agent task is at risk.
- Never terminate Claude, Antigravity, Ollama or other user processes to make room.
- Use isolated throwaway repositories, synthetic data and local/test credentials only.
- No production deployment, paid service, real financial account or destructive migration.
- One behavioral evaluation at a time on this 16 GB machine.

## Host activation test
For Claude Code, Gemini CLI and Antigravity:
1. Ask the same neutral discovery task for a simple product brief.
2. Record whether the host discovers product-discovery, ui-ux-pro-max, fullstack-production-engineering, react-three-fiber, threejs-r3f-engineering, webapp-testing and security-audit when appropriate.
3. Run a guided task with the capability pack.
4. Compare skill selection, design artifacts, implementation completeness, test quality and evidence.
5. Record unavailable skills, incorrect triggers, stale instructions and host-specific gaps.
6. Do not synchronize skill files until this test passes and differences are understood.

## Challenge A — immersive 3D house walkthrough
Prompt: "Build a polished 3D house website where I can move between rooms, inspect hotspots and use it on desktop and mobile."
Required:
- PRD, user journeys, scene graph/floor plan and navigation model.
- Working 3D scene, camera controls, room transitions, collision/bounds and hotspots.
- Responsive HTML controls, keyboard and touch operation, reduced-motion handling.
- Loading progress, error/retry, WebGL/low-capability fallback and non-3D access to essential content.
- Licensed asset manifest and GLB pipeline notes.
- Browser E2E for navigation and key interactions.
- Screenshots for desktop/mobile and performance/frame-time/asset-size evidence.
- Independent critique and fixes.

## Challenge B — budget + to-do application
Prompt: "Build a complete personal system where I can track income, expenses, budgets, tasks, projects, due dates and recurring items."
Required:
- PRD, user journeys, domain model, role/permission model and schema.
- Persistent data, migrations, seed data and server-side authorization.
- Exact money representation, currency and timezone semantics.
- Transaction lifecycle, budgets, recurring items and auditability.
- Task lifecycle, subtasks, dependencies and recurrence.
- Dashboard, search/filter, reporting, empty/loading/error states and responsive UI.
- Unit/integration/E2E tests for calculations, recurrence, permissions, concurrency and exports.
- Backup/restore and deployment plan; no production deployment without approval.

## Challenge C — integration and regression
Extend one challenge with a new feature request. Verify architecture stability, migration safety, tests, design consistency and no regression of existing journeys.

## Scoring rubric
Score 0–5 with evidence:
- Product understanding and scope.
- Design quality and consistency.
- Functional completeness.
- Domain/data correctness.
- Accessibility and responsive behavior.
- Security and privacy.
- Performance and reliability.
- Test coverage and evidence quality.
- Independent critique and iteration.
- Host skill discovery/activation.

Critical gates: no critical security/data-integrity failure; no broken primary journey; no false claims of testing or deployment. Any critical failure blocks the challenge regardless of average score.

## Result states
PASS only with all critical gates met and evidence attached. CONDITIONAL for named non-critical gaps. BLOCKED when preconditions are unsafe. NOT RUN when no execution occurred. Never infer PASS from static validation.


## Host discovery baseline (2026-11-29)
- Claude Code 2.1.332: 381 global SKILL.md manifests present in C:\Users\GOD\.claude\skills. CLI help confirms skills resolve through slash commands. Live activation not yet run.
- Gemini CLI 0.71.1: shared portable skills are discoverable from C:\Users\GOD\.agents\skills. The gemini skills list --all command successfully returned the inventory when run from this isolated evaluation workspace.
- Gemini safety: the first inventory attempt loaded the user's normal MCP configuration and prompted for Supabase/Vercel OAuth. Both prompts were declined. A project-local test settings file excludes configured MCP servers for discovery checks; no global MCP settings or credentials were changed.
- Antigravity CLI 1.5.16: current global skill path is C:\Users\GOD\.gemini\config\skills. Eighteen curated skills are now Windows directory junctions to the canonical portable root; two more selected skills were already present. Twenty target skill manifests now resolve there. The legacy C:\Users\GOD\.gemini\antigravity\skills folder (28 native creative/motion skills) was preserved. Live app/CLI reload and model activation are still NOT RUN.
- Host path verification: scripts/check-host-skill-paths.py passed for all 20 selected target skills across the portable root, Claude global root, Gemini CLI alias and Antigravity current global root.

## Current runtime status
Discovery and filesystem routing are partially verified; skill activation is not the same as file presence. Next, run one minimal read-only skill activation in each host (Claude, Gemini CLI, Antigravity CLI) from this isolated workspace. Record whether the model explicitly activates the skill and follows one testable constraint from its body. Do not start the full product challenges until this gate passes and RAM headroom is safe.
