# Product Build Platform — SETUP Milestone

## Objective
A short natural-language brief should be enough for JARVIS to start a controlled product-building workflow that produces a complete, reviewed website or business application. The user should not need to manually choose every technology or specialist.

## Architecture
- JARVIS: user intent, project classification, plan, approval gates, worker dispatch when available, integration and final synthesis.
- Specialist runtimes: scoped discovery, design, frontend, 3D, backend, QA and security work.
- Engineering OS: shared capability packs, standards, workflows, templates, skill routing and evaluation plans.
- Agent Control Plane: lifecycle metadata and status only; not a second orchestrator.
- Human owner: approves material scope changes, paid services, credentials, destructive data operations and production releases.

## One-line prompt behavior
Example: "Build a 3D house website that lets me navigate room to room."
1. Classify as immersive 3D website.
2. Inspect repository, current stack, asset availability, Git state and active ownership.
3. Produce compact PRD and assumptions; ask only one blocking question at a time.
4. Load website/immersive capability pack and product quality pack.
5. Select only relevant installed skills and verify host availability.
6. Produce design system, scene/navigation plan, asset plan and architecture.
7. Delegate independent tasks with explicit path ownership and contracts.
8. Build vertical slices and integrate.
9. Run real browser, accessibility, visual, performance and failure-path checks.
10. Independent critique, fix/retest, then report release readiness. Deployment still requires approval.

Example: "Build a budget and to-do system where everything is tracked."
1. Classify as full-stack business application.
2. Discover users, roles, budget semantics, task lifecycle, recurrence, reports and privacy assumptions.
3. Produce PRD, domain model, permission matrix, schema and migration plan.
4. Load full-stack business application and product quality packs.
5. Implement persistent data and business rules before polishing dashboard-only visuals.
6. Test calculations, recurrence/timezones, permissions, concurrency, exports and complete user journeys.
7. Independently review UX, security, accessibility and performance.
8. Release only after evidence and owner approval.

## Quality contract
A product is complete only when the applicable gates in standards/product-quality-gates.md pass. "Build succeeded" and "looks good in one screenshot" are insufficient.

## Current implementation boundary
This milestone adds shared orchestration guidance and capability routing. It does not modify JARVIS core, implement the dispatch bridge, install packages, copy skill content or deploy apps. Eighteen curated product skills are linked into Antigravity's current global skill directory with Windows directory junctions; canonical skill files remain in the portable root. Gemini CLI skill discovery has been verified. Claude skill files are present and its CLI exposes slash-skill resolution. Antigravity's current global path is wired, but live model activation/reload remains unverified. See catalogs/product-build-capability-matrix.md and registry/antigravity-product-skill-links.json.

## Next verification
Use evals/product-build-evaluation-plan.md. Run one challenge at a time after machine memory headroom is safe. First verify a live skill activation in Claude and Antigravity and a guided skill activation in Gemini CLI; then test the JARVIS dispatch design separately. Run Challenge A and Challenge B sequentially.


## JARVIS external worker dispatch
The external worker dispatch bridge is a separate design gate, not an assumed existing feature. JARVIS already has internal specialist delegation; dispatch to installed external runtimes is still unimplemented. The proposed architecture, permission boundaries, envelope and rollout stages are documented in docs/JARVIS-WORKER-DISPATCH-DESIGN.md; its tests are in evals/jarvis-worker-dispatch-test-plan.md. JARVIS core was not modified. Implementation waits for the active JARVIS work to finish, a clean ownership boundary, a dated backup/baseline and explicit approval of the first rollout stage.
