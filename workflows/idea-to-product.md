# Workflow: Idea to Finished Product

## 0. Protect the workspace
Read project instructions; inspect Git status, current processes/agent ownership, runtime and deployment shape. Preserve dirty files and never overlap file ownership.

## 1. Interpret the request
Classify the request as website, immersive 3D experience, business application, internal tool, or hybrid. Identify audience, core outcome, constraints, risk and likely domain. For vague prompts, make reversible assumptions and ask only one blocking question at a time.

## 2. Discover and specify
Create a concise PRD: problem, roles, top journeys, MVP, non-goals, acceptance criteria, states, data needs, security/privacy and success metrics. Research comparable patterns and authoritative technical documentation. Record assumptions.

## 3. Inspect and decide
Inspect existing stack, reusable components, skills, MCPs, source code and assets. Select relevant capability packs from the product-build capability matrix. Record ADRs for meaningful architectural choices. Do not use every available skill.

## 4. Design
Generate a product-specific visual direction and design system. Define tokens, typography, layout, component patterns, navigation, content hierarchy and responsive behavior. Create key screen/scene flows before broad implementation. Review against references without copying assets or brand identity.

## 5. Model and contract
For data-driven products, define entities, relationships, ownership, invariants, permissions, state transitions, API contracts, migrations and seed strategy. For 3D products, define scene graph, camera/navigation, asset pipeline, interactions and fallback behavior.

## 6. Plan and delegate
Split into vertical slices with stable interfaces. Give each worker a task envelope with explicit paths, ownership, dependencies, tests, timeout and stop conditions. Parallelize independent work only. One owner per file set.

## 7. Implement
Build end-to-end slices. Keep design tokens and contracts authoritative. Use test-first for domain rules and defects. Do not use mock data as if it were persistence. Do not add external services or paid APIs without approval.

## 8. Integrate and verify
Run type/lint/build, unit/integration/E2E, accessibility, security, visual and performance checks as applicable. Use a real browser. Verify critical journeys with deterministic test data. Inspect logs, console, network and responsive states.

## 9. Critique and iterate
Conduct an independent visual/product critique. Rank defects by severity and user impact. Fix and re-run affected checks. Require a second pass; more passes when critical or high-severity defects remain.

## 10. Release and hand off
Deploy only with approval and correct credentials. Verify production behavior, migrations, health, monitoring and rollback. Provide a concise handoff: what shipped, links, evidence, limitations, risks and next steps.

## Stop conditions
Stop and request approval for destructive data changes, production deployments, billing/account changes, external messages, secrets, paid services, legal/financial claims or scope changes with material consequences.
