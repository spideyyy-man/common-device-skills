# Testing and Verification Standard

## Test strategy
- Derive tests from acceptance criteria, risk and system boundaries.
- Unit-test deterministic domain logic; integration-test real adapters, routes and persistence; contract-test public interfaces.
- Use end-to-end tests for critical user journeys, not as a substitute for lower-level coverage.
- Keep fixtures deterministic, isolated and representative; clean up reliably.
- Test negative paths: malformed input, missing identity, denied access, duplicates, timeouts and partial failure.

## Test-first discipline
- For bugs, reproduce the defect with a failing test before changing implementation.
- For features, establish expected behavior before implementation where practical.
- Do not weaken, delete, skip or over-mock a test to obtain a green run.
- A test that does not exercise the changed behavior is not evidence.

## Verification record
- Run focused tests first, then relevant suite, static analysis, type checks and build.
- Record exact command, environment, exit code and meaningful output.
- Distinguish PASS, FAIL, BLOCKED, NOT RUN and NOT APPLICABLE.
- Never claim tests passed when they were not executed.
- Note flaky tests, quarantines, coverage gaps and environment-specific assumptions.

## Release evidence
- Verify migrations, feature flags, configuration and rollback path.
- Smoke-test deployed behavior only with authorization and safe test data.
- Attach reproducible evidence to the task handoff.