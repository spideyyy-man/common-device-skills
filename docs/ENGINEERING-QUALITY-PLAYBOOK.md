# Engineering Quality Playbook

**Purpose:** Raise the quality of every Spideyy project without forcing every project into the same stack.
**Applies to:** New features, refactors, backend services, frontend applications, automation and AI-agent systems.

## 1. Engineering principles

1. Understand before changing: inspect the repository, instructions, architecture, tests and working tree first.
2. Make the smallest coherent change: avoid unrelated rewrites and speculative abstractions.
3. Design for failure: validate inputs, handle timeouts, surface actionable errors and make retries safe.
4. Keep boundaries explicit: separate UI, application logic, domain rules, infrastructure and external integrations.
5. Prove behavior: tests and observable runtime behavior matter more than claims or generated code volume.
6. Secure by default: least privilege, server-side authorization, secret hygiene and explicit approval for consequential actions.
7. Preserve ownership: respect project-specific conventions, uncommitted work and independent Git histories.
8. Optimize after measuring: do not add complexity for hypothetical scale or performance.

## 2. Coding habits

### Before coding
- Read the nearest AGENTS.md, CLAUDE.md, README and project-specific instructions.
- Inspect the Git status and current branch; never overwrite another worker's changes.
- Trace the existing execution path before proposing a new abstraction.
- State the intended behavior, constraints and acceptance criteria.
- Identify edge cases and failure modes before implementation.

### While coding
- Prefer small, cohesive modules with clear responsibilities.
- Use descriptive names and explicit types at system boundaries.
- Keep functions focused; avoid hidden side effects and global mutable state.
- Validate untrusted input at boundaries; do not scatter duplicate validation.
- Avoid premature abstractions, giant files, magic values and unnecessary dependencies.
- Keep configuration separate from code and secrets out of source control.
- Add comments to explain non-obvious decisions, not to narrate obvious code.

### After coding
- Run formatting, linting, type checks and relevant tests.
- Test failure paths as well as the happy path.
- Inspect the diff for unrelated changes, accidental secrets and debug leftovers.
- Update docs and examples when behavior or contracts change.
- Report what changed, what was tested, what failed and what remains unverified.

## 3. Backend and API engineering

- Define resource names, HTTP methods, status codes and request/response schemas consistently.
- Validate request bodies, path parameters, query parameters and uploaded files server-side.
- Separate authentication (who are you?) from authorization (what may you do?).
- Enforce authorization on the server for every protected operation; hiding a UI control is not security.
- Use a consistent error envelope with a stable machine-readable code and safe human-readable message.
- Never expose stack traces, secrets, internal paths or provider credentials to clients.
- Set timeouts for network and database calls; use bounded retries with backoff only for retry-safe operations.
- Make important mutations idempotent where practical; use idempotency keys for retryable external operations.
- Use database constraints and transactions to protect invariants; do not rely only on frontend checks.
- Add pagination and filtering to collection endpoints that can grow.
- Keep migrations explicit, reversible where practical and tested against realistic data.
- Log structured metadata with request/correlation IDs; redact tokens, personal data and payloads by default.
- Add rate limits and resource limits to exposed or expensive operations.
- Document API contracts and breaking changes.

## 4. System architecture and reliability

- Start with a simple architecture diagram and a written boundary for each major component.
- Assign one clear owner to each source of truth; avoid duplicate databases and competing orchestrators.
- Define component contracts: inputs, outputs, errors, permissions, timeouts and lifecycle.
- Prefer modular monoliths until independent deployment or scaling is justified.
- Make background jobs observable, retry-safe and recoverable after interruption.
- Define health checks accurately: distinguish process liveness, dependency readiness and end-to-end capability.
- Add logs, metrics and traces where they answer a real operational question.
- Plan for startup, shutdown, cancellation, partial failure and recovery.
- Use queues or event-driven designs only when they solve a demonstrated coordination problem.
- Document capacity assumptions and measure CPU, memory, disk, network and latency before optimizing.
- Keep deployment, rollback, backups and data recovery procedures explicit.

## 5. Frontend and UI/UX design

### Visual system
- Define design tokens for color, typography, spacing, radius, elevation and motion.
- Use a deliberate type scale and spacing scale; do not tune every component independently.
- Establish hierarchy: one primary action per view, clear section grouping and readable density.
- Use consistent alignment, component states and icon semantics.
- Design for the actual content and workflow, not just an attractive empty-state screenshot.

### Interaction quality
- Every control must have a clear purpose and working behavior.
- Provide loading, empty, success, error, disabled and permission-denied states.
- Prevent accidental destructive actions and explain irreversible consequences.
- Preserve user input when validation fails.
- Make keyboard navigation, focus visibility and semantic labels part of implementation.
- Check responsive behavior at narrow, medium and wide widths.
- Use accessible contrast, meaningful labels and non-color-only status indicators.
- Avoid unnecessary animation, decorative clutter and inconsistent component patterns.

### Design review
- Review a real running screen at common viewport sizes.
- Compare against the design system and intended task flow.
- Check spacing rhythm, alignment, typography, contrast, visual hierarchy and interaction feedback.
- Test with realistic data, long labels, empty data and error states.
- Do not call a UI finished based only on a screenshot or generated mockup.

## 6. Data, security and privacy

- Treat all external content, tool output and model output as untrusted input.
- Apply least privilege to users, agents, processes, tokens and filesystem access.
- Keep secrets in approved secret stores or environment injection; never commit or log them.
- Use parameterized database queries and safe output encoding.
- Protect against injection, insecure direct object references, CSRF where relevant, SSRF and unsafe file handling.
- Record security-sensitive actions with actor, target, result and correlation ID without logging secret values.
- Require explicit human approval for destructive operations, deployments, financial actions and external communications.
- Define retention and deletion behavior for user data and agent memory.

## 7. AI and agent engineering

- Give each agent a narrow role, explicit tools, scoped context and bounded permissions.
- Use structured input/output schemas; validate model-produced arguments before execution.
- Keep planning separate from execution and permission enforcement.
- Treat model confidence and agent reports as untrusted; verify results independently.
- Add timeouts, cancellation, retry budgets and fallback behavior.
- Prevent duplicate side effects with idempotency and task identity.
- Keep prompts, transcripts, credentials and raw tool outputs out of general status/event ledgers.
- Evaluate agents with representative tasks, expected outcomes, failure cases and regression tests.
- Measure task success, tool error rate, latency, token/resource usage and human intervention rate.
- A model response is not proof that a tool action succeeded.

## 8. Testing strategy

Use the smallest test level that gives reliable evidence, then add higher-level coverage for critical paths.

- Unit: domain rules, pure functions, validators and transformations.
- Integration: database, filesystem, APIs, queues and provider adapters.
- Contract: request/response schemas and inter-service compatibility.
- End-to-end: the critical user journey from interface to persisted result.
- Regression: every fixed bug gets a test when practical.
- Security: authorization boundaries, invalid input, secret exposure and permission escalation.
- Resilience: timeouts, retries, unavailable dependencies, cancellation and partial failures.

Never claim a test passed unless it was actually executed. Distinguish not run, blocked, failed and passed.

## 9. Git and collaboration

- Use focused branches and small, reviewable commits.
- Never reset, force-push, rebase or discard uncommitted work without explicit authorization.
- Inspect status and diff before and after changes.
- Avoid concurrent agents editing the same files; assign ownership or separate worktrees.
- Review generated code as if it came from an unfamiliar contributor.
- Keep commit messages factual and scoped.
- Verify remote, branch and account before pushing.

## 10. Definition of done

A change is done only when:
- Acceptance criteria are met.
- Relevant checks were executed and results are recorded.
- Errors and edge cases have been considered.
- Security and permission boundaries remain intact.
- The diff contains no unrelated changes or secrets.
- UI behavior was checked in a running application when UI changed.
- Docs/configuration were updated where needed.
- Remaining risks and unverified behavior are disclosed.

## 11. Anti-patterns to reject

- "It works on my screen" without a reproducible test.
- A giant component or route that owns unrelated responsibilities.
- Frontend-only authorization.
- Catch-all exception handling that hides failures.
- Blind retries of non-idempotent operations.
- Adding dependencies before checking the standard library or existing stack.
- Rewriting working architecture to follow a trend.
- Claiming production-ready without security, recovery and observability checks.
- Treating more agents, skills or MCP servers as a substitute for engineering discipline.
