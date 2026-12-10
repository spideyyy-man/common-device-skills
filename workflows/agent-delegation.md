# Workflow: Agent Delegation and Approval

## Task envelope
- Task ID and requesting owner
- Goal and acceptance criteria
- In-scope paths and explicit out-of-scope paths
- Allowed tools/capabilities and data classifications
- Relevant context references (not copied secrets)
- File ownership and concurrency constraints
- Deadline/timeout, cancellation and stop conditions
- Required output schema and verification evidence
- Approval requirements for side effects

## Execution
1. Choose a specialist only when its capability is needed.
2. Grant least privilege; do not pass broad filesystem or account access.
3. Keep one owner per file set; parallelize independent tasks only.
4. Validate all returned content and tool arguments.
5. Human-confirm destructive, privileged or external side effects.
6. Verify changes independently before integration.
7. Return changed paths, checks, risks and unresolved questions.

Never pass raw prompts/transcripts/secrets to lifecycle telemetry. Lifecycle status is metadata, not an orchestration channel.

## External runtime branch
Use docs/JARVIS-WORKER-DISPATCH-DESIGN.md only when delegating to Claude Code, Gemini CLI, Antigravity CLI or another process outside JARVIS's internal AgentRuntime.

1. Treat external dispatch as a separate CONFIRM-level action; never trust or task-grant it in the initial implementation.
2. Validate the typed envelope and exact approval preview before starting the worker.
3. Select READ or PROPOSE first. WRITE_SCOPED requires a dedicated worktree and verified OS-level isolation.
4. Use fixed executable paths and argument builders; no model-generated shell command or environment injection.
5. Enforce one worker per path set, one worker at a time initially, resource limits, timeout and process-tree cancellation.
6. Collect only allowlisted artifacts; validate paths, links, sizes, schemas and provenance.
7. JARVIS independently reviews the diff and evidence. Merge, deploy, publish and production data changes require separate owner approval.
8. Send only lifecycle metadata to Agent Control Plane; never prompts, transcripts, raw outputs or secrets.

Test plan: evals/jarvis-worker-dispatch-test-plan.md. Do not implement in JARVIS core until the design/approval/baseline gate is satisfied.
