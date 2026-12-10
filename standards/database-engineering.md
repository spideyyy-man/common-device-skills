# Database Engineering Standard

## Data model and integrity
- Model entities, ownership, lifecycle and invariants before choosing tables.
- Enforce invariants in the database with primary, foreign, unique, check and not-null constraints.
- Define delete/update behavior explicitly; avoid accidental cascades across tenant boundaries.
- Store money as integer minor units or an exact decimal type, never binary floating point.
- Use UTC instants for event timestamps; distinguish date-only and local-time values.
- Use parameterized queries and least-privilege database roles.

## Query and transaction design
- Design indexes from measured query patterns and selectivity; inspect query plans.
- Detect N+1 access, unbounded scans, missing pagination and lock contention.
- Use transactions for multi-step invariants; choose isolation deliberately.
- Make migrations deterministic, repeatable where possible and safe under partial failure.

## Migration and recovery
- Prefer expand → deploy compatible code → backfill → verify → contract.
- Backfills must be resumable, bounded, observable and idempotent.
- Define rollback/forward-fix, lock impact, duration and deployment ordering.
- Destructive DDL, bulk deletion or irreversible data transforms require explicit approval and verified backup/restore path.
- Test migrations against representative data in an isolated environment.

## Tenant isolation and verification
- Use database-enforced row-level security where appropriate; test policies as anon, user and service roles.
- Never expose service-role credentials to clients.
- Test cross-tenant reads/writes, constraint violations, rollback and concurrent updates.
- Record query-plan evidence and migration outcomes; do not infer performance from schema appearance.