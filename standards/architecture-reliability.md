# Architecture and Reliability Standard

## Architecture
- Start with the simplest design that satisfies known requirements and quality constraints.
- Define boundaries, ownership, data flow, failure domains and external dependencies.
- Prefer modular monoliths until independent scaling, deployment or ownership is justified.
- Make sync/async boundaries, consistency expectations and API contracts explicit.
- Record consequential trade-offs in a short ADR.

## Resilience
- Set bounded connection, request, job and shutdown deadlines.
- Retry only transient and safe-to-repeat operations; use exponential backoff, jitter and retry budgets.
- Use idempotency keys for side effects and durable state for jobs.
- Bound queue depth, concurrency, payload size and resource consumption.
- Define dead-letter, replay, poison-message and operator recovery procedures.
- Apply circuit breakers/bulkheads only where they solve a demonstrated failure mode.

## Operations
- Separate liveness from readiness and dependency health.
- Emit structured logs, metrics and traces with correlation identifiers.
- Define service-level indicators and objectives for critical user journeys.
- Ensure graceful shutdown drains or safely requeues in-flight work.
- Document capacity assumptions, dependency failure behavior and recovery steps.
- Test timeout, overload, duplicate delivery, partial failure and restart scenarios.