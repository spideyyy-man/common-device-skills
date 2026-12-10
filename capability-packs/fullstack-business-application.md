# Capability Pack: Full-Stack Business Application

## Trigger
Use for budgeting, personal finance trackers, to-do systems, project management, CRM, inventory, booking, operations dashboards and other persistent multi-user or multi-entity applications.

## Required sequence
1. Product/domain discovery: standards/product-discovery.md and templates/product-requirements-brief.md.
2. Domain modelling: templates/domain-model.md; identify actors, roles, entities, state machines, invariants and audit history.
3. Architecture and implementation: activate fullstack-production-engineering, production-architecture, neon-postgres or the matching database skill, vercel-react-best-practices, shadcn and vercel as appropriate to the existing stack.
4. UX and design: activate ui-ux-pro-max, design-taste-frontend, impeccable, design-system, figma and 21st-ui-build as relevant.
5. Security: activate security-audit; apply database RLS and authorization standards.
6. Quality: activate webapp-testing, agent-browser, chrome-devtools, a11y-debugging, dogfood, qa-review and fullstack-production-engineering testing guidance.
7. Apply standards/fullstack-product-delivery.md, standards/database-engineering.md, standards/backend-api.md, standards/security-privacy.md, standards/product-quality-gates.md and workflows/business-application-build.md.

## Finance-specific rules
- Define supported currencies and conversion policy; never silently convert currencies.
- Use integer minor units or exact decimal types for money; document rounding.
- Separate accounts, categories, budgets, transactions, transfers, recurring schedules and savings goals where required.
- Define pending/posted/voided/refunded semantics if relevant.
- Ensure every transaction is attributable, auditable and idempotent where created through retryable flows.
- Avoid implying accounting, banking, investment, tax or regulatory compliance unless explicitly scoped and independently verified.

## Task/productivity rules
- Define task lifecycle, priorities, due dates, recurrence/timezone, dependencies, subtasks, assignment, completion and archival.
- Prevent dependency cycles if task graph dependencies are supported.
- Specify reminder delivery, snooze, deduplication and permission behavior.
- Make bulk actions, undo and export behavior explicit.

## Required output
PRD, domain model, role/permission matrix, schema/migrations, business-rule tests, working responsive UI, seeded demo data, E2E journey evidence, backup/restore notes, security review and release handoff.

## Do not
- Build CRUD screens before the domain model.
- Store money in floating-point values.
- Rely only on client-side authorization.
- Treat demo data as persisted data.
- Claim a complete system when create/read/update/delete, reporting, permissions and error states are missing.
