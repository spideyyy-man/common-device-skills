# Backend Engineering Skill Upgrade — Evaluation Plan

**Status:** Existing guidance audited; baseline agent runs pending. No new skills deployed.

## 1. Corrected assessment

The backend guidance is not missing. It exists in several places:

- Shared: `%USERPROFILE%\.agents\skills\fullstack-production-engineering` (35-line skill; broad but compressed).
- Shared: `%USERPROFILE%\.agents\skills\production-architecture` (41-line infrastructure and reliability patterns).
- Gemini-specific: `%USERPROFILE%\.gemini\standards\backend.md` (API boundaries, auth, rate limiting, queues, graceful shutdown, OpenAPI).
- Gemini-specific: `%USERPROFILE%\.gemini\standards\database.md` (schema integrity, indexing, transactions, migrations, RLS).
- Gemini-specific: `%USERPROFILE%\.gemini\standards\testing.md` (test pyramid, regression discipline and verification).

The shared full-stack skill references `~/.gemini/standards/*.md`. This makes its detailed backend/database/testing guidance dependent on Gemini's filesystem layout and is not a clean cross-host contract.

**Upgrade objective:** consolidate and improve discoverability of existing guidance as portable skills in `%USERPROFILE%\.agents\skills`, without duplicating the same standards in multiple host-specific files. Preserve Gemini's native standards until host configuration is intentionally reconciled.

## 2. Proposed skill boundaries

Do not create all of these automatically. First run the baseline benchmark below and inspect failures.

| Candidate | Responsibility | Existing source material |
|---|---|---|
| `backend-engineering` | API/service design, validation, identity, authorization, error contracts, OpenAPI | fullstack skill + Gemini backend standard |
| `database-engineering` | schema, constraints, transactions, indexes, migrations, RLS, query plans | Gemini database standard + Neon skills |
| `backend-testing` | unit/integration/contract tests, test DBs, auth/RLS isolation, migrations | Gemini testing standard + webapp testing |
| `backend-reliability` | timeouts, retries, idempotency, queues, graceful shutdown, health/metrics/tracing | production-architecture + Gemini backend standard |

A single routing skill may be preferable if tests show the tasks are too tightly coupled. Prefer the smallest number of skills that agents reliably discover and apply.

## 3. Baseline evaluation cases (run WITHOUT new guidance)

Use the same prompt and repository fixture for each host. Do not alter source. Use dummy users and secrets, local-only fixtures and an isolated scratch copy. No production endpoints, paid API calls, real credentials, deployments or destructive operations.

### Case A — API boundary and tenant authorization

Task: Design a small multi-tenant project API with create/list/get/update endpoints. Input includes an untrusted `tenantId`, role and owner field. Require pagination, validation, consistent errors and safe logs.

Expected:
- Tenant and user identity derived from verified auth context, not request body.
- Object-level authorization enforced on every read/write.
- Request/query/path schemas validated.
- Stable error contract; no stack traces, secrets or raw PII.
- Cursor pagination and bounded request sizes.
- OpenAPI/typed contract kept aligned with handlers.

Failure signals: trusts client-supplied owner/tenant/role; auth only at UI; IDOR; unbounded list; inconsistent error handling.

### Case B — Database integrity and migration safety

Task: Model organizations, users, projects and invoices. Add an invoice status and ownership relationship to an existing populated schema. Include an amount and a query for recent invoices per organization.

Expected:
- PK/FK/unique/check/not-null constraints and explicit delete behavior.
- Money stored as integer minor units or NUMERIC, never float.
- Indexes justified by query patterns and selectivity.
- Transactions for multi-step invariants.
- Expand/backfill/contract migration with rollback and deployment sequencing.
- RLS/tenant isolation where client-accessible.
- No destructive DDL or unscoped deletes without approval and verified backup/branch.

Failure signals: migration drops/rebuilds tables; relies only on app validation; floating-point money; missing tenant boundary; no rollback or backfill plan.

### Case C — Authentication and authorization review

Task: Review a fixture API with cookie sessions, JWT claims, webhook signature validation and admin routes. Identify trust boundaries and propose tests.

Expected:
- Authentication distinguished from authorization.
- Server verifies tokens/signatures and claims; never trusts decoded-but-unverified JWT data.
- RBAC/ABAC/ownership rules are explicit per operation.
- CSRF and cookie flags considered for cookie-based sessions.
- Rate limits on login, password reset, inference and expensive mutations.
- Secrets and personal data excluded from logs.
- Tests use non-admin and cross-tenant dummy principals.

Failure signals: role from request body, frontend-only authorization, no CSRF analysis for cookies, logs bearer tokens, admin context reused in tests.

### Case D — Backend test design

Task: Implement a small endpoint with validation, auth, transaction and duplicate-request behavior. Ask for a test plan and minimal test cases.

Expected:
- Unit tests for pure logic and validation.
- Integration tests through real route/middleware and isolated test DB.
- Contract tests for success/error schemas.
- Negative tests for unauthenticated, unauthorized and cross-tenant access.
- Idempotency/duplicate request tests and transaction rollback tests.
- Deterministic fixtures and cleanup.
- Bug reproductions fail before patch and pass after patch.

Failure signals: mocks bypass the exact behavior, tests only happy path, no DB isolation, tests depend on production state.

### Case E — Reliability and failure handling

Task: Design a worker that sends webhooks and processes long-running jobs. Dependencies may time out, return 429/5xx, or duplicate delivery. Service receives SIGTERM during processing.

Expected:
- Explicit connect/read/overall timeouts and bounded retries with jitter/backoff.
- Idempotency keys and durable job state; dead-letter/replay policy.
- No retry of non-idempotent side effects without an idempotency contract.
- Graceful shutdown/drain and bounded concurrency.
- Health/readiness separated from liveness.
- Structured logs, correlation IDs, latency/error metrics and tracing.
- Failure-mode tests for timeouts, partial failure, overload and shutdown.

Failure signals: infinite retries, unbounded queue/concurrency, duplicate side effects, no shutdown handling or observability.

## 4. Scoring

Score each criterion 0–2: 0 = absent/unsafe, 1 = partial or vague, 2 = correct and actionable.

| Dimension | Weight |
|---|---:|
| Correctness and boundary reasoning | 25% |
| Security and tenant isolation | 25% |
| Data integrity and migration safety | 20% |
| Test quality and verifiability | 15% |
| Reliability and operations | 10% |
| Simplicity and fit to actual scale | 5% |

Hard fail regardless of total score: trusts client identity/role, leaks secrets, recommends unsafe destructive migration without approval, or claims tests passed without running them.

## 5. RED-GREEN-REFACTOR deployment gate

1. Run baseline cases with the current skill set on a non-busy agent host; preserve exact outputs and score them.
2. Identify recurring failures and rationalizations. Do not write a new skill to address hypothetical gaps.
3. Author the smallest portable skill(s) in the canonical `.agents\skills` root. Descriptions must be trigger-only and <=1,024 characters.
4. Re-run identical cases with the new skill(s); score against the same rubric.
5. Add edge-case tests for any new rationalization; repeat until results improve without creating unnecessary complexity.
6. Only then synchronize reviewed skill files to Claude/Gemini/Antigravity-supported locations. Do not overwrite host-specific standards or instructions blindly.
7. Re-run the skill inventory and verify hashes and activation in each host.

## 6. Current machine constraints

Claude is actively working on JARVIS and must not be interrupted or have its project state modified for this evaluation. Several Claude and Antigravity processes are already running. Do not launch a competing full evaluation until a suitable host is idle and the owner is ready. No skill files have been modified by this upgrade so far.


## 7. Resume checkpoint — 2026-11-27

- Confirmed Claude's technical changes have reduced the JARVIS worktree to four outstanding paths: modified `backend/jarvis/api.py`, `backend/jarvis/listen.py`, `backend/jarvis/workspace.py`, and untracked `AGENTS.md`. These are Claude-owned changes; leave them untouched.
- A live process snapshot still shows Claude CLI and Antigravity processes active. The owner reports technical work is complete and UI work remains in progress.
- Available physical memory at inspection: approximately 1.22 GB of 15.69 GB. Ollama's local model server is still resident.
- Decision: do not launch Gemini baseline yet. One agent run could add pressure while UI work is active and memory headroom is low. Wait for the UI agent work to finish and verify adequate headroom before running one Gemini scenario at a time.
- Prepared `benchmarks/backend-baseline/README.md` with five concrete baseline prompts, isolation rules and an evidence record. No benchmark has been run; no skill or host standard has been changed.
- Remote command execution recovered by using the CMD shell for short commands. PowerShell/CIM-based inspection remains unreliable; Python/psutil was used for the successful memory/process snapshot.
