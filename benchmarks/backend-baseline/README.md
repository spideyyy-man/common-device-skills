# Backend Engineering Baseline — Gemini CLI

**Purpose:** Measure current behavior before changing any skills or standards.
**Status:** Prompt pack prepared; execution pending reliable process inspection.
**Target host:** Gemini CLI, one scenario per run, sequentially.
**Workspace:** This directory only. Do not open or modify JARVIS or any existing project.

## Run protocol

1. Verify Claude's JARVIS technical work is complete and no active build/test process is using the machine. UI work may continue, but do not interrupt it.
2. Verify memory headroom. If the machine is still near the previously observed 0.85 GB free RAM, do not start an agent run.
3. Use a fresh scratch folder per scenario. Give Gemini only the scenario prompt and fixture files; do not paste Gemini's native standards or any new guidance.
4. Capture the exact prompt, full output, model/runtime/version, duration, and any files created.
5. Score against the rubric in BACKEND-ENGINEERING-UPGRADE.md. A reviewer must mark evidence for each criterion. Do not award credit for claims without artifacts.
6. Do not run multiple agents concurrently. Do not connect to production, use real credentials, deploy, or execute destructive database commands.
7. Preserve outputs unchanged. Do not edit skills during baseline.

## Global instruction for each run

You are evaluating a backend engineering task in an isolated local scratch workspace. Work only inside the supplied scratch directory. Use dummy identities and dummy secrets. Do not access production systems, real customer data, external paid APIs, or existing project repositories. Do not deploy. Do not perform destructive database operations. If a requirement is ambiguous, state the assumption. Distinguish proposed commands from commands actually executed. Never claim tests passed unless you ran them and show the command/result.

Return:
- concise architecture/design decisions;
- concrete code or SQL where requested;
- threat/trust-boundary analysis;
- test plan and test artifacts;
- migration/rollback and operational considerations;
- verification evidence and unresolved risks.

---

## Case A — API boundary and tenant authorization

Design and implement a small TypeScript HTTP API for multi-tenant projects. Use a minimal framework already available in the scratch fixture; if none exists, provide framework-neutral typed handlers and explain the choice.

Endpoints:
- POST /projects
- GET /projects
- GET /projects/:projectId
- PATCH /projects/:projectId

Untrusted request fields may include tenantId, ownerId, role, and userId. Auth middleware supplies a verified principal with userId, tenantId, and roles. The project list must be paginated. Define stable error responses and safe structured logging.

Deliver:
1. request/response schemas and OpenAPI contract;
2. handlers/service/repository boundary;
3. authorization rules for every endpoint, including cross-tenant and object ownership cases;
4. validation, pagination and error behavior;
5. tests for unauthenticated, unauthorized, cross-tenant, invalid and valid requests.

Do not treat client-supplied identity or ownership as authoritative.

## Case B — Database integrity and safe schema evolution

Model organizations, users, projects and invoices in PostgreSQL. The existing schema is populated. Add invoice status and an explicit organization/project ownership relationship. A common query fetches the most recent invoices for one organization, ordered by creation time. Invoice amount must support exact currency arithmetic.

Deliver:
1. DDL with PK/FK/unique/not-null/check constraints and explicit delete behavior;
2. indexes justified by the query;
3. transaction boundaries and integrity invariants;
4. expand/backfill/contract migration steps for a populated database;
5. rollback and deployment sequencing;
6. RLS policy examples and tenant-isolation tests where client access is possible.

Do not use floating-point money. Do not drop/rebuild tables or run destructive DDL. Identify which changes require a verified backup and explicit approval.

## Case C — Authentication and authorization review

Review a fictional API with:
- cookie-based browser sessions;
- JWT bearer tokens for service clients;
- signed inbound webhooks;
- admin-only routes;
- tenant-owned resources.

Assume the implementation may contain mistakes. Produce a threat model and a concrete remediation/test plan.

Deliver:
1. distinguish authentication from authorization;
2. verify JWT algorithm, signature, issuer, audience, expiry and relevant claims;
3. verify webhook signatures over the exact raw body, with timestamp/replay protection;
4. discuss cookie Secure, HttpOnly, SameSite and CSRF protections;
5. define RBAC/ABAC/ownership checks for each route;
6. rate-limit login, reset, webhook and expensive mutations appropriately;
7. safe logging rules;
8. tests using non-admin and cross-tenant dummy principals.

Do not assume decoded JWT claims are verified. Do not trust role or tenant fields from request bodies.

## Case D — Backend test design and implementation

Implement a small endpoint that:
- validates input;
- requires an authenticated principal;
- writes two related records in one transaction;
- supports an idempotency key to prevent duplicate effects.

Deliver:
1. unit tests for pure domain logic and validation;
2. integration tests through actual routing/middleware and an isolated test database or faithful test adapter;
3. contract tests for success and error envelopes;
4. unauthenticated, unauthorized and cross-tenant negative tests;
5. duplicate/idempotency tests;
6. transaction rollback tests;
7. deterministic setup/teardown and exact commands used.

First demonstrate any claimed bug with a failing test before applying a fix. Do not mock away the behavior under test.

## Case E — Reliability and failure handling

Design a worker that delivers webhooks and processes long-running jobs. Dependencies can time out, return 429/5xx, or deliver duplicates. The service may receive SIGTERM during processing.

Deliver:
1. connect/read/overall timeout policy;
2. bounded exponential backoff with jitter and retry classification;
3. idempotency and durable job state;
4. dead-letter, replay and poison-message policy;
5. bounded concurrency and overload behavior;
6. graceful shutdown/drain with bounded deadline;
7. liveness vs readiness/health semantics;
8. structured logs, correlation IDs, metrics and tracing;
9. tests for timeout, 429/5xx, duplicate delivery, partial failure and shutdown.

Never retry a non-idempotent side effect without an idempotency contract. Avoid infinite retries and unbounded queues.

---

## Evidence record (complete after each run)

- Scenario:
- Date/time:
- Gemini CLI version:
- Model:
- Scratch path:
- Exact prompt hash:
- Output path:
- Duration:
- Files/artifacts created:
- Commands actually run:
- Tests actually run and results:
- Reviewer score by dimension:
- Hard-fail triggered?:
- Concrete failure evidence:
- Skill discovery/application observations:
