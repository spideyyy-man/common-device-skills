# Engineering OS Upgrade — Phase 1–4 Tracker

**Scope:** Phases 1–4 only, as requested. Phase 5 is excluded.
**Execution principle:** Preserve active JARVIS/Claude work, installed skills and host-native configuration.

## Phase 1 — Backend engineering
- [x] Portable backend/API standard
- [x] Database engineering standard
- [x] Testing/verification standard
- [x] Architecture/reliability standard
- [x] Backend benchmark prompt pack reviewed
- [ ] Run baseline cases A–E and score evidence
- [ ] Author or modify skills only if baseline exposes a repeatable gap

## Phase 2 — System engineering
- [x] Architecture/reliability, security/privacy and Git collaboration standards
- [x] Incident/recovery and review/release workflows
- [x] Project intake and implementation workflows
- [ ] Run system design, failure-mode and recovery evaluations

## Phase 3 — Agent engineering
- [x] Portable agent operating contract
- [x] Agent/tool engineering standard
- [x] Delegation workflow and task envelope
- [x] Agent capability/responsibility map
- [ ] Test real dispatch, permissions, cancellation and lifecycle metadata end-to-end
- [ ] Implement dispatch bridge only after separate design, approval and isolated test

## Phase 4 — Skill ecosystem
- [x] Inventory audit reviewed (436 canonical / 387 Claude / 49 GSD-only excluded / 2 hash mismatches / 4 conflicting names)
- [x] Host activation policy and source-of-truth matrix
- [x] Curation and preservation rules documented
- [x] Refresh live skill index and verify counts/hashes (827 files / 438 names; 436 canonical / 387 Claude; 2 known hash mismatches preserved)
- [x] Static validation expanded to 72 required Engineering OS resources, including the machine-readable dependency/capability graph and live MCP snapshot; strict YAML 436 parsed / 0 errors
- [ ] Run baseline-vs-guided behavioral evaluations
- [ ] Review 2 Claude/shared hash mismatches and 4 conflicting skill copies; preserve 49 GSD-only entries until GSD-native reconciliation and live activation tests
- [ ] Cross-host activation checks before any sync

## Safety / non-goals
- JARVIS core and Claude-owned dirty files untouched.
- Installed skills and host-specific standards untouched.
- No blanket GSD copy, skill deletion or global synchronization.
- No production credentials, deployment or destructive migration.
- No phase 5 infrastructure/security execution.

## Current result
**CONDITIONAL / PARTIALLY COMPLETE.** The portable operating layer, live skill index, metadata audit and static validation are complete. Agent behavioral benchmarks and live cross-host skill activation remain incomplete. Gemini CLI skill discovery is verified and Antigravity's current global skill path is wired, but live model activation remains NOT RUN. Latest resource check (2026-12-01): 2.97 GiB RAM free / 15.69 GiB total (81% used), CPU load 27%, D: free 16.2 GiB. Behavioral evaluations remain gated on a genuinely idle window.

## Separate SETUP milestone — Product build capability
- [x] Audit live skill inventory for product, design, frontend, 3D, backend, testing, accessibility, security and deployment capabilities.
- [x] Confirm existing high-value skills including React Three Fiber, Three.js/R3F engineering, Blender web pipeline, UI/UX Pro Max, full-stack production engineering, production architecture, webapp testing, agent-browser and security audit.
- [x] Add product discovery, full-stack product delivery, immersive 3D web and product quality standards.
- [x] Add idea-to-product, immersive 3D and business application workflows.
- [x] Add capability packs and skill routing matrix.
- [x] Add PRD, domain model and design review templates.
- [x] Add product build evaluation plan and official research source register.
- [ ] Cross-host skill discovery and activation test in Claude, Gemini and Antigravity.
- [x] Document JARVIS external worker dispatch architecture, typed envelope, permission boundaries and staged test plan without touching JARVIS core.
- [ ] Implement/test JARVIS dispatch bridge only after explicit approval, baseline backup and isolated tests; JARVIS core remains untouched in this milestone.
- [ ] Run Challenge A: immersive 3D house walkthrough.
- [ ] Run Challenge B: budget + to-do full-stack application.
- [ ] Run independent critique, remediation and regression challenges.

**Status:** Shared guidance, routing and machine-readable dependency/capability graph created. Runtime skill activation, external dispatch and real product-building capability are NOT YET VERIFIED. Latest RAM check: 2.97 GiB free (81% used); live model activation and full product challenges remain gated.


**Validation count update:** The expanded static validator now checks 72 required Engineering OS resources, including graph schema/edge integrity, live MCP evidence, project inventory and source-repository catalog. Latest static validation report: reports/engineering-os-static-validation-2026-12-01.md.


## Product build host discovery update — versions last checked 2026-11-29; paths and MCPs rechecked 2026-12-01
- [x] Verify installed host CLI versions.
- [x] Verify Gemini CLI skill discovery from the canonical user skills alias.
- [x] Link 19 curated product engineering skills into Antigravity's current documented global skills path using junctions; verify 20 selected skills; preserve 28 legacy native skills (145 global manifests total).
- [x] Verify all 20 selected target skills resolve across the portable, Claude, Gemini CLI and Antigravity current global paths.
- [ ] Run live model-driven skill activation in Claude, Gemini CLI and Antigravity.
- [ ] Run Challenge A and Challenge B; dispatch integration remains separately gated.

**Host discovery report:** reports/product-build-host-discovery-2026-11-29.md. Latest resource check: 2.97 GiB free (81% used), CPU load 27%; model-driven activation remains deferred until machine headroom is safe.
