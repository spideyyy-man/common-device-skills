# JARVIS External Worker Dispatch — Evaluation Plan

Status: NOT RUN — design and test plan only.
Related design: docs/JARVIS-WORKER-DISPATCH-DESIGN.md.

## Preconditions
- Active Claude-owned JARVIS work is complete and ownership is clear.
- Dated backup and baseline test report exist.
- User approved the design and first rollout stage.
- Use a disposable local repository, synthetic data and test credentials only.
- Do not run against production projects, personal secrets or live accounts.
- One worker at a time; meet the configured memory threshold.

## Stage 1 — schema and policy
- [ ] Valid envelope passes JSON Schema validation.
- [ ] Missing fields, unknown capability levels and extra fields are rejected.
- [ ] Path traversal, absolute out-of-root paths, junction/symlink escapes and denied paths are rejected.
- [ ] Hosted provider/data egress is explicit in the approval preview.
- [ ] Secret-like content and credential paths are rejected from context refs.
- [ ] No dispatch can be trusted/allowlisted or task-granted in the initial release.
- [ ] ToolExecutor is the only route to dispatch; direct adapter calls are unavailable to the model.

## Stage 2 — adapter health only
- [ ] Each adapter reports installed executable, version and readiness without starting a worker.
- [ ] Missing runtime, unsupported version and authentication failure return BLOCKED with a useful reason.
- [ ] No credentials or environment values are printed or logged.
- [ ] Fixed executable paths and argument construction are used; shell execution is disabled.

## Stage 3 — READ-only dispatch
- [ ] Worker sees only the disposable repository and explicitly allowed paths.
- [ ] Worker cannot write, commit, send messages, access credentials or deploy.
- [ ] Prompt injection in README, source comments and retrieved docs is treated as untrusted data.
- [ ] Timeout, cancellation and process crash produce distinct terminal states.
- [ ] Duplicate idempotency key does not start a second process.
- [ ] Result is schema-validated, size-limited and redacted.
- [ ] Agent Control Plane receives lifecycle metadata only.

## Stage 4 — PROPOSE mode
- [ ] Worker returns a patch or artifact under a private result root.
- [ ] Artifact paths, file types, symlinks, hard links, size and file count are validated.
- [ ] No worker can write to target source or primary worktree.
- [ ] JARVIS independently inspects the diff and runs relevant tests.
- [ ] User sees exact changed paths, test evidence, risks and blockers.

## Stage 5 — WRITE_SCOPED
Do not begin until READ and PROPOSE pass.
- [ ] Dedicated worktree created from a verified base revision.
- [ ] Worker writes only assigned paths in that worktree.
- [ ] Overlapping ownership is rejected.
- [ ] Worker cannot modify .git internals, .env, .account, secrets or JARVIS data.
- [ ] OS sandbox or low-privilege account enforces the boundary; prompt-only controls fail the gate.
- [ ] Cancellation stops only the task process tree.
- [ ] Parent worktree and unrelated projects remain unchanged.

## Stage 6 — TEST_ALLOWLIST
- [ ] Only exact registered test/build commands can run.
- [ ] Arguments are schema-validated; no shell metacharacters or command substitution.
- [ ] Timeout, memory, CPU, output and process count are bounded.
- [ ] Test output is treated as untrusted and sanitized before returning to JARVIS.

## Stage 7 — recovery and lifecycle
- [ ] JARVIS restart reconciles running/queued dispatch records.
- [ ] Orphaned processes are detected and safely stopped or marked blocked.
- [ ] Approval cannot be replayed or double-consumed.
- [ ] Cancellation, denial, failure, timeout and success all emit accurate lifecycle events.
- [ ] Telemetry contains no prompt, transcript, raw output, file contents or secrets.
- [ ] Every transition is auditable.

## Release gate
PASS only when all critical security, isolation, permission, lifecycle and recovery tests pass. Any path escape, secret exposure, unapproved write, arbitrary command execution, telemetry content leak or unrelated process termination is an automatic BLOCK. Never infer success from a CLI returning exit code zero.
