# Full-Stack Product Delivery Standard

## Architecture
- Inspect the existing repository, framework, deployment and database before choosing a stack.
- Prefer the project's established stack. For greenfield React products, evaluate Next.js App Router + TypeScript; do not force it onto unrelated projects.
- Separate presentation, application/domain logic, persistence and external adapters.
- Define API contracts, validation, error semantics, ownership and authorization before parallel implementation.
- Keep server state, local UI state and URL state distinct.
- Use migrations as the source of truth for schema changes; never rely on undocumented dashboard-only edits.

## Data and domain
- Model entities, lifecycle, ownership, invariants, relationships and audit needs before UI CRUD.
- Money uses integer minor units or exact decimal types; never IEEE-754 floating point.
- Use explicit timezone, currency, locale, recurrence and rounding policies.
- Enforce important invariants in the database and trusted server boundary.
- Use transactions for multi-record invariants and idempotency for retryable commands.
- Paginate, filter and sort on the server for unbounded datasets.

## Application completeness
- Include authentication only when needed, and enforce authorization server-side.
- Include empty, loading, error, success, offline, disabled and permission-denied states where relevant.
- Build search, filtering, sorting, pagination, import/export and audit history when requirements demand them.
- Include onboarding, sensible defaults, validation, destructive-action confirmation and undo/recovery where appropriate.
- Provide realistic seed/demo data without embedding real personal data.

## Delivery
- Implement vertical slices that work end-to-end.
- Keep contracts stable before parallelizing work.
- Run migrations and integration tests against an isolated environment.
- Verify a production build, deployment configuration, environment variables, health checks and rollback path.
- Never claim production readiness from a development server or a green build alone.
