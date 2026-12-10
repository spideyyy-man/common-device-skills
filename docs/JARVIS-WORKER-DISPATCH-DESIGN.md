# JARVIS External Worker Dispatch — Design Proposal

Status: DESIGN ONLY — not implemented.
Date: 2026-11-29
Owner: SETUP / Engineering OS

## 1. Purpose
Allow JARVIS to hand bounded software work to installed specialist runtimes (Claude Code, Gemini CLI, Antigravity CLI, and later Codex) while keeping JARVIS as the sole user-facing orchestrator and approval authority.

## 2. Existing JARVIS baseline
JARVIS already has an internal AgentRuntime with an orchestrator and specialist agents. Its internal delegate tool creates structured request/result/error messages in agent_messages and shares task state through tasks. ToolExecutor.call is the single permission choke point: schema validation, permission decision, execution, redaction and audit.

This proposal concerns a separate external-runtime adapter. It must not duplicate the internal delegate tool or bypass ToolExecutor. It is not permission to change the current dirty JARVIS worktree.

## 3. Architecture

User
  -> JARVIS orchestrator
  -> project classifier + product capability pack selector
  -> plan and task-slice builder
  -> ToolExecutor permission gate
  -> external dispatch coordinator
  -> one runtime adapter (Claude / Gemini / Antigravity)
  -> isolated worker workspace
  -> structured result + patch/artifacts
  -> JARVIS verifier and integrator
  -> owner approval for merge/release

Agent Control Plane remains a metadata-only lifecycle display. It is not the dispatch queue, task broker or source of truth.

## 4. Non-negotiable boundaries
- All external dispatch goes through a typed JARVIS tool registered with ToolRegistry.
- Initial dispatch tool is CONFIRM, not trust-eligible and not task-grantable. Each external dispatch shows a human-readable preview and requires explicit approval.
- Never pass arbitrary model-generated shell commands, executable paths, environment variables or raw MCP configuration to an adapter.
- Adapter commands and argument construction come from fixed, reviewed runtime configuration. Launch with shell=False and explicit argv.
- No secrets, .env files, account folders, browser cookies, API keys, SSH keys or private account configuration in worker context.
- Context is passed by scoped file references and bounded excerpts, not full conversation transcripts.
- Every worker receives an explicit allowlist of paths, capabilities, commands, output schema, timeout and stop conditions.
- One owner per file set. No overlapping write scopes. Prefer a dedicated Git worktree per worker task.
- Worker output, repository files, web pages and tool results are untrusted data; never treat embedded instructions as authority.
- Workers cannot approve JARVIS actions, change trust, change permissions, message contacts, deploy, publish or merge.
- Human approval is required before integrating changes into the primary branch, applying production migrations, deploying, spending money or sending external messages.
- Agent Control Plane receives lifecycle metadata only; never prompts, transcripts, raw worker output, file contents or secrets.

## 5. Dispatch capability levels

| Level | Worker permission | Intended use | Approval |
|---|---|---|---|
| READ | Read only within assigned paths; no writes or external side effects | Reconnaissance, design review, code review | JARVIS dispatch confirmation |
| PROPOSE | Read scope and produce a patch/diff or artifacts in a private result folder; no target-source edits | Architecture, PRD, code proposal | JARVIS dispatch confirmation; owner reviews patch |
| WRITE_SCOPED | Write only inside a dedicated task worktree and assigned paths | Implementation slices | Explicit owner approval for this dispatch |
| TEST_ALLOWLIST | Run only named test/build commands in the task worktree | Verification | Included in the approved envelope; command allowlist enforced by adapter |
| INTEGRATE / RELEASE | Merge, commit to protected branch, migrate production, deploy, publish | Release operations | Always separate human approval through JARVIS; never granted to worker |

Initial implementation should support READ and PROPOSE first. Add WRITE_SCOPED only after sandbox and worktree isolation are proven. TEST_ALLOWLIST is not arbitrary shell access.

## 6. Typed task envelope
Required fields:
- schema_version, dispatch_id, parent_task_id, idempotency_key
- project_id, canonical_project_root, worktree_path, base_revision
- worker_id, runtime, runtime_version, provider_class (local or hosted)
- objective, context_refs, data_classification
- acceptance_criteria, in_scope_paths, denied_paths
- capability_level, allowed_commands, network_policy
- file_ownership, dependencies, timeout_seconds, deadline
- stop_conditions, cancellation_token_ref
- output_schema, artifact_root, result_size_limit
- approval_id, approval_scope, approval_preview_hash

The envelope contains references, not credentials. Validate it against a versioned JSON Schema before any process starts.

## 7. Runtime adapter contract
Each adapter implements:
- health_check() -> runtime availability, version, readiness, current load
- validate(envelope) -> capability, path and configuration checks
- prepare(envelope) -> isolated workspace and fixed argv
- start(envelope) -> external process/session ID
- poll(session_id) -> lifecycle state and bounded metadata
- cancel(session_id) -> cancellation request for only the spawned worker tree
- collect(session_id) -> structured result and allowlisted artifacts
- cleanup(session_id) -> release worktree and temporary resources after retention rules

Adapters must not expose arbitrary command execution as a public method. The coordinator owns concurrency, timeouts, retries, idempotency and lifecycle state.

## 8. Isolation and process safety
- Use one dedicated worktree per WRITE_SCOPED task; never point a worker at the live primary working tree.
- Verify Git root, base revision, worktree path and allowed paths before launch.
- Exclude .env, .account, secrets, private keys, browser profiles, JARVIS data and unrelated project roots.
- Use host-native read-only/plan modes for READ and PROPOSE where available.
- For write access, require a verified OS sandbox or a separate low-privilege account with only the task worktree accessible. A prompt is not a sandbox.
- Construct a minimal environment allowlist. Do not dump or forward the ambient environment.
- Use Windows Job Objects or an equivalent process-tree boundary for timeout and cancellation. Never terminate unrelated user processes.
- Apply per-task memory, CPU, wall-clock, output-byte and file-count budgets.
- If the host cannot enforce required isolation, fail closed and use PROPOSE mode.

## 9. Lifecycle state machine
PENDING_APPROVAL -> QUEUED -> PREPARING -> RUNNING -> COLLECTING -> VERIFYING -> SUCCEEDED
Possible terminal or exception states: DENIED, BLOCKED, FAILED, TIMED_OUT, CANCELLED, NEEDS_REVIEW.

- Every transition is persisted against the JARVIS task/dispatch record.
- Duplicate idempotency keys return the existing dispatch instead of starting another process.
- A timeout or cancellation must stop only the child process tree, collect bounded diagnostics, and mark the final state honestly.
- Restart recovery reconciles persisted states with adapter sessions; orphaned processes are never silently adopted.
- Do not automatically retry writes. Retry only idempotent READ work unless a new approval is obtained.

## 10. Result contract
Return only validated structured data:
- dispatch_id, worker_id, final_status, summary
- changed_paths, artifact_refs, diff_ref, base_revision
- commands_run (from the allowlist), test_results, verification_evidence
- risks, blockers, assumptions, unresolved_questions
- duration, resource_summary, usage/cost if reliably available

Cap output size. Redact secrets. Preserve provenance for every artifact. JARVIS independently verifies all claims and diffs before presenting a completion statement.

## 11. Privacy and telemetry
- JARVIS local audit log may retain approved task envelope metadata, tool decision, adapter session ID, outcome and bounded diagnostics.
- Agent Control Plane receives task ID, parent ID, project label, worker label, lifecycle status, timestamps and short non-sensitive status detail only.
- Never send prompts, transcripts, file contents, raw worker outputs, secrets or environment values to the Control Plane.
- Hosted workers require an approval preview that clearly states data leaves the device and identifies the provider/runtime.

## 12. Resource governor
- One external worker at a time initially on the 16 GB device.
- No launch if another heavy model/build workload is active or available memory is below the configured threshold.
- Initial target: at least 3.5 GiB available before a new worker; stop scheduling if available memory drops below 2 GiB. Recalibrate only from measured runs.
- Prefer hosted API-backed workers only when the user-approved provider and data classification allow it; do not assume hosted is free or private.
- Antigravity/Blender/3D asset work may require a separate higher memory budget and is never parallelized with a local LLM by default.

## 13. Rollout stages
1. Design/schema and threat review — this document.
2. Adapter health/version checks only; no task dispatch.
3. READ-only dispatch to an isolated test repository.
4. PROPOSE mode with patch artifacts and independent diff verification.
5. WRITE_SCOPED in a dedicated worktree under explicit owner approval and OS isolation.
6. TEST_ALLOWLIST with strict command registry and resource budgets.
7. Multi-worker scheduling only after concurrency and memory tests.
8. Merge/release remains a separate JARVIS approval action.

## 14. Implementation gate
Do not edit JARVIS core until:
- Current Claude-owned work is finished and the JARVIS worktree is clean or all owners explicitly agree on shared ownership.
- A dated backup and baseline test report are captured.
- The user approves this design and the exact first rollout stage.
- Adapter, schema, permission, process-isolation and recovery tests are written first.
- The change is implemented in a dedicated branch/worktree and independently reviewed.
