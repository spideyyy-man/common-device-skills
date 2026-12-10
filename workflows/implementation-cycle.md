# Workflow: Implementation Cycle

1. Understand: read local instructions, inspect code paths and reproduce current behavior.
2. Specify: define acceptance criteria, edge cases and compatibility expectations.
3. Design: choose the smallest coherent change; document consequential trade-offs.
4. Implement: follow existing conventions, keep ownership boundaries and avoid unrelated edits.
5. Verify: run focused tests, then relevant suite, type/lint/build and real UX checks as applicable.
6. Review: inspect diff, security boundaries, performance implications and failure handling.
7. Handoff: list changed paths, exact checks, outcomes, risks and next step.

For bugs, establish a failing regression test before the fix. For uncertain behavior, run a minimal experiment. Never label unexecuted checks as passed.