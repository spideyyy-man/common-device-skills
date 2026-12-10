# Product Quality Gates

A product can be visually polished and still be broken. Completion requires evidence across all applicable dimensions.

## Required gates
1. Product: problem, audience, user journeys, scope and measurable acceptance criteria.
2. Design: coherent visual direction, reusable tokens/components, responsive layouts and meaningful content hierarchy.
3. Functionality: every visible control works; critical journeys pass; loading/error/empty/success states are handled.
4. Data: constraints, transactions, ownership, migration and backup/restore behavior are verified.
5. Accessibility: target WCAG 2.2 AA; automated scans plus keyboard, focus, zoom and screen-reader spot checks.
6. Security: threat review, server-side authorization, secret handling, dependency review and applicable OWASP ASVS controls.
7. Performance: production-like measurements; Core Web Vitals targets where measurable; 3D-specific frame and asset budgets.
8. Reliability: timeouts, cancellation, retry/idempotency, error reporting, backups and recovery.
9. Compatibility: supported browsers, viewport sizes, input methods and reduced-motion behavior.
10. Release: production build, deployment smoke test, migrations, monitoring, rollback and handoff.

## Evidence rules
- State PASS / FAIL / BLOCKED / NOT RUN / N/A for each gate.
- N/A requires a reason. BLOCKED and NOT RUN are not PASS.
- A screenshot is visual evidence, not proof of business logic or authorization.
- A build passing is not proof that critical user journeys work.
- Automated accessibility/security tools do not prove complete conformance or security.
- No award-winning or production-ready claim without a reviewable evidence package.

## Iteration loop
Build → run checks → inspect actual UI → collect defects → prioritize by user impact/risk → fix → rerun relevant checks → independent review. Do not stop after the first visually plausible implementation.
