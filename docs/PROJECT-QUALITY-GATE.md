# Project Quality Gate

Use this checklist before merging, shipping or declaring a feature complete. Mark items honestly; use N/A only with a reason.

## Change definition
- [ ] User problem and expected behavior are clear.
- [ ] Acceptance criteria are testable.
- [ ] Scope and affected modules are identified.
- [ ] Existing project instructions and architecture were read.
- [ ] Git status was checked; existing changes are preserved.

## Design and architecture
- [ ] Component/module responsibilities are clear.
- [ ] Data flow and source of truth are understood.
- [ ] Interfaces and error contracts are explicit.
- [ ] No unnecessary abstraction, duplicate state or competing orchestrator was introduced.
- [ ] Failure, timeout, cancellation and recovery paths were considered.

## Backend and data
- [ ] Inputs are validated at trusted boundaries.
- [ ] Authentication and authorization are enforced server-side.
- [ ] Database constraints/transactions protect important invariants.
- [ ] External calls have timeouts and bounded retry behavior.
- [ ] Errors are safe, consistent and actionable.
- [ ] Logs are structured and redact sensitive data.

## Frontend and UX
- [ ] Visual hierarchy, typography, spacing and alignment are consistent.
- [ ] Loading, empty, success, error and disabled states exist where relevant.
- [ ] Every visible control works and has clear feedback.
- [ ] Responsive layouts were checked.
- [ ] Keyboard navigation, focus and accessible labels were checked.
- [ ] Realistic and edge-case content was tested.

## Security and permissions
- [ ] No secrets, tokens or private data were added to source or logs.
- [ ] Least-privilege access is maintained.
- [ ] Untrusted input and model/tool output are validated.
- [ ] Destructive or externally visible actions require the intended approval.
- [ ] No permission boundary was weakened.

## Verification
- [ ] Formatter and linter passed, or deviations are explained.
- [ ] Type checks passed, or deviations are explained.
- [ ] Relevant unit and integration tests passed.
- [ ] Critical user journey was tested where appropriate.
- [ ] Failure paths and regression cases were tested.
- [ ] Test results are actual execution results, not assumptions.

## Release and handoff
- [ ] Diff was reviewed for unrelated edits and debug leftovers.
- [ ] Docs, configuration and migration notes were updated.
- [ ] Rollback/recovery implications are understood.
- [ ] Remaining risks and unverified items are listed.
- [ ] Completion report states changed files, checks run and outcomes.

## Review outcome
- **PASS:** All critical items are satisfied; N/A items have reasons.
- **CONDITIONAL:** No critical safety/security/data issue, but named non-blocking work remains.
- **BLOCK:** Any critical acceptance, security, data integrity, permission or verification requirement is unmet.


## Product-build-specific gates
For a new website or application, also apply:
- standards/product-quality-gates.md.
- templates/product-requirements-brief.md and templates/domain-model.md for domain-driven applications.
- templates/design-review-scorecard.md for independent visual/product critique.
- workflows/idea-to-product.md plus the relevant immersive 3D or business application workflow.
- catalogs/product-build-capability-matrix.md to activate only relevant skills.
- Do not declare a product complete based only on a successful build or attractive screenshot. Attach browser, accessibility, data/security and performance evidence as applicable.
