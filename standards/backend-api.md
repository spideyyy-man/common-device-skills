# Backend & API Engineering Standard

## Design and contracts
- Define resource boundaries, ownership, invariants, request/response schemas and stable error contracts before handlers.
- Separate transport, application/domain logic and persistence where justified; avoid ceremonial layers.
- Validate body, path, query, headers, files, webhooks and environment configuration at trust boundaries.
- Fail fast on invalid required configuration; never silently substitute insecure defaults.

## Identity and authorization
- Authentication establishes identity; authorization decides whether identity may act on a resource.
- Derive user, tenant, role and ownership from verified server-side identity, never client fields.
- Enforce object-level authorization on every protected read/write, including nested resources and bulk operations.
- Use explicit RBAC/ABAC/ownership rules; default deny when policy is missing or ambiguous.
- Protect cookie sessions against CSRF; validate JWT signature, issuer, audience, expiry and algorithm; verify webhook signatures and replay windows.

## API behavior
- Use consistent status codes and machine-readable error codes; never expose stack traces, SQL errors or internal paths.
- Bound payload size, pagination, filters, uploads, execution time and expensive operations.
- Use cursor pagination for large/changing collections where appropriate.
- Make retryable mutations idempotent with stable keys and durable deduplication.
- Version public contracts deliberately; keep OpenAPI/typed schemas aligned with handlers.
- Rate-limit authentication, search, inference, expensive reads and mutations.

## Reliability and observability
- Set connect/read/overall deadlines for network and database calls.
- Retry only transient failures and safe-to-repeat operations; use bounded exponential backoff with jitter and retry budgets.
- Emit structured logs with correlation IDs; redact credentials, tokens and sensitive payloads.
- Separate liveness, readiness and dependency health.

## Verification
- Use strict types and explicit schemas at public boundaries.
- Use parameterized queries and safe output encoding.
- Test unauthenticated, unauthorized, cross-tenant, malformed, oversized, duplicate and failure cases.
- Test authorization through the real middleware/route path.
- Document operational assumptions and API compatibility.
