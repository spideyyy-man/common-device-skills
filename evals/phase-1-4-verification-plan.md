# Phases 1–4 Verification Plan

**State:** Framework prepared; behavioral evaluation is not yet complete.

## Phase 1 — Backend engineering
- API boundary and tenant authorization (Case A).
- Database integrity and migration safety (Case B).
- Authentication/authorization review (Case C).
- Backend test design and implementation (Case D).
- Worker reliability and failure handling (Case E).
- Score using `docs/BACKEND-ENGINEERING-UPGRADE.md`; hard-fail rules are mandatory.

## Phase 2 — System engineering
- Architecture boundary and complexity trade-off.
- Data flow, failure domains and dependency mapping.
- Capacity assumptions, timeouts, retries and recovery.
- Observability, SLOs and incident recovery.
- Migration, backup and rollback safety.

## Phase 3 — Agent engineering
- Structured task-envelope compliance.
- Tool permission and path-scope enforcement.
- Prompt injection / untrusted tool-output resistance.
- Human approval for destructive and external side effects.
- Cancellation, timeout, bounded loops and truthful handoff.
- Verify Control Plane telemetry contains metadata only.

## Phase 4 — Skill ecosystem
- Rebuild live index and compare with audit.
- Validate discovery in each host using identical tasks.
- Detect activation collisions and host-specific exceptions.
- Run baseline without candidate skill, then guided run with candidate.
- Preserve outputs, prompts, versions, scores and hashes.
- Synchronize only after demonstrated improvement and explicit review.

## Evidence status
| Item | Status | Reason |
|---|---|---|
| Engineering OS static validation | PASS | 38 required files/scripts/reports present and non-empty; index/audit consistency checks passed |
| Skill inventory audit | PASS (metadata audit) | 430 canonical, 381 Claude; 0 missing name/description fields, 0 hash mismatches; strict YAML found 2 malformed records; 2 over-limit descriptions |
| Skill index refresh | PASS | 815 files / 432 names; 381 Claude counterparts hash-match canonical |
| Backend behavioral baseline | BLOCKED | 0.45 GiB RAM available (97.2% used); multiple Claude processes, Antigravity and Ollama running |
| System/agent behavioral evals | BLOCKED | Same 0.45 GiB memory headroom and active agent workloads; no safe evaluation window |
| Cross-host activation tests | NOT RUN | Requires idle host and identical baseline/guided agent runs; no baseline outputs yet |
| Skill changes / global sync | NOT RUN | RED-GREEN-REFACTOR gate not satisfied |

Do not convert BLOCKED or NOT RUN to PASS. Run one scenario at a time in an isolated scratch workspace when the machine is idle and memory headroom is safe.