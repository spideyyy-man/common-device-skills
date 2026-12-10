# Device-Level Agentic Architecture

**Decision:** Hybrid architecture — one local orchestration authority, specialized agent runtimes, and a shared device capability/resource layer.

**Last reconciled:** 2026-11-27  
**Device:** HYATT-ADMIN (Windows 11)

## 1. Architectural roles

| Layer | Existing component | Responsibility | Boundary |
|---|---|---|---|
| Central orchestration | JARVIS at `D:\spideyy\Automation and Agents\Jarvis` | Conversation, planning, internal specialist delegation, memory, workflow execution, permission decisions | The only component intended to own a task plan and authorize its own tool calls |
| Specialist workers | Claude Code, Gemini CLI, Antigravity, Codex | Focused engineering, research, implementation, visual work and review | Independent runtimes; must report lifecycle events and obey project/device instructions |
| Shared resource layer | `D:\spideyy\_engineering-os` | Canonical skills, source repositories, compatibility notes, resource registry and host adapters | Source of truth for reusable resources; not an agent runtime |
| Shared device capabilities | Local MCP servers and approved local APIs | Browser, filesystem, GitHub, Blender, FFmpeg, Context7 and other device operations | Per-host registrations remain explicit; a server being installed does not mean every agent can access it |
| Observability/control plane | `D:\spideyy\agent-control-plane` | Agent lifecycle ledger, project status, notifications, local status UI and owner self-chat | Status and catalog workflow; not a general-purpose shell or task executor |
| Project systems | Project OS, System Command Center, project repositories | Project/task records, device telemetry and domain-specific work | Keep each project's data and Git history independent |

JARVIS already contains an orchestrator and specialist agents. Do not build a second general-purpose orchestrator inside the status dashboard. The missing bridge is controlled delegation from JARVIS to the external worker runtimes.

## 2. Target interaction

```mermaid
flowchart TD
  U[Owner request] --> J[JARVIS orchestrator]
  J --> P[Plan and permission check]
  P -->|internal task| S[JARVIS specialist agents]
  P -->|external task| D[Agent dispatch adapter]
  D --> C[Claude Code]
  D --> G[Gemini CLI]
  D --> A[Antigravity]
  C --> R[Shared resources and device tools]
  G --> R
  A --> R
  S --> R
  R --> M[Approved MCP servers / local APIs]
  C --> E[Lifecycle event reporter]
  G --> E
  A --> E
  S --> E
  E --> O[Agent Control Plane]
  O --> U
```

The diagram describes the target, not a claim that external dispatch is already implemented.

## 3. Shared resource and tool rules

### Skills
- Canonical portable skill root: `C:\Users\GOD\.agents\skills`.
- Claude Code's native global skill root remains `C:\Users\GOD\.claude\skills`; synchronize reviewed portable skills there.
- Gemini CLI and Antigravity use their supported shared Agent Skills locations. Avoid duplicate copies that create precedence conflicts.
- Preserve host-specific commands, hooks, subagents and plugin skills in their native locations.
- Keep source checkouts under `_engineering-os\repos`; a clone is a reference source, not an installed runtime.

### MCP and local capabilities
- Keep the canonical sanitized inventory in `registry/mcp-catalog.json`; `scripts/audit-mcp-configs.ps1` audits host registrations without printing arguments or environment values. Track server identity, launcher, transport, required runtime, supported hosts, auth mode, permissions and health status.
- Generate or reconcile each host's configuration from that inventory; do not assume Claude, Gemini, Antigravity and ChatGPT share MCP registrations automatically.
- Prefer the same reviewed local launcher for a given server across hosts. Use explicit interpreter paths or `cmd.exe /c` wrappers where Windows batch launchers require them.
- Avoid registering the same remote provider twice in one host unless there is a documented reason.
- Do not expose broad local APIs or credentials directly to an agent. Put a permission-checking adapter in front of sensitive actions.

### ChatGPT
- Use the connected device/files workflow to retrieve selected skills and inspect approved device resources.
- This is on-demand access, not automatic discovery of local skills or local MCP servers. Do not claim native MCP parity where the account/host does not provide it.

## 4. Permission and trust boundaries

1. JARVIS keeps its existing READ / CONFIRM / TRUSTED model enforced in its tool executor.
2. External agent dispatch must be a structured task request, not unrestricted shell access.
3. Each worker receives only the project paths, tools and context needed for its task.
4. File writes, destructive Git operations, deployment, account changes, external messages and credential actions retain their existing human approval requirements.
5. OAuth consent is completed by the account owner in the provider's official flow. Never capture or paste OAuth codes, state values, passwords, tokens or API keys into chat or logs.
6. OpenWA remains loopback-only. Its API key must never be passed to agents. WhatsApp remains limited to the owner's direct self-chat and the explicitly implemented status/catalog-approval workflow.
7. Lifecycle reports contain task metadata only — never prompts, transcripts, tool outputs or secrets.
8. A worker's report, a local model's suggestion or a WhatsApp message is not permission to perform an unrelated irreversible action.

## 5. Verified baseline on 2026-11-27

| Area | Verified state |
|---|---|
| Shared skill index | 717 `SKILL.md` files across 359 unique skill names in the recorded baseline |
| Source vault | 39 source-vault checkouts plus 3 pre-existing local repositories catalogued |
| GSD Core | 1.23.0 installed for Claude Code and Antigravity; restart those hosts before using the new workflows |
| Claude user MCP registry | 8 unique user-level entries: Agent Browser, Blender, Chrome DevTools, CodeBurn, Context7, FFmpeg skill, GitHub and Supabase; sanitized cross-host inventory is in `registry/mcp-catalog.json` |
| Claude local MCP health | Last completed health check: seven local servers connected; Supabase required authentication |
| Remote MCP auth | Supabase, Vercel and Neon were recorded as requiring owner authentication; Vercel plugin was updated to 0.57.0 to address the earlier invalid-scope failure |
| Gemini MCP health | Last recorded: Neon, Context7, Gemini API docs, GitHub, Agent Browser, Blender, FFmpeg, CodeBurn and Chrome DevTools connected; Supabase and Vercel required authentication; Playwright was intermittent |
| Agent lifecycle | Hooks and `agent-report.ps1` write to the append-only event ledger; the control plane can show active, blocked, completed and stale work |
| Device Control Plane | `127.0.0.1:8790` responded with live project and agent status; OpenWA reported ready and self-chat identity verified |
| JARVIS | `127.0.0.1:8765/health` returned HTTP 200 during this reconciliation; it is already a local orchestrator with internal specialist agents and a permission-enforcing tool executor |
| Local model service | `ollama list` and `ollama ps` responded; `jarvis-model` was loaded at 3.9 GB and 100% CPU, with about 0.85 GB free RAM. The control-plane HTTP probe timed out and marked Ollama unavailable. A model tool-call probe is deferred until the device has more headroom |
| External dispatch | Not yet implemented as a controlled JARVIS-to-Claude/Gemini/Antigravity adapter |

These are dated observations. Re-run host health checks after restarts or configuration changes.

## 6. Remaining implementation sequence

### Phase A — Finish host connectivity
- Complete owner-approved Supabase, Vercel and Neon OAuth flows where needed.
- Re-run `claude mcp list` and `gemini mcp list` in their native interactive sessions.
- Confirm each configured server can execute a harmless read-only test.
- Revisit Playwright only if a workflow actually needs it; Agent Browser already covers the core browser automation requirement.

### Phase B — Stabilize the central orchestrator
- Diagnose Ollama availability and memory pressure without changing the selected model blindly.
- Run JARVIS doctor and verify a real model tool call, not merely an HTTP health response.
- Preserve the current JARVIS working tree; it contains uncommitted changes. Do not reset, overwrite or rebase them.

### Phase C — Add external-agent dispatch
- Define a provider-neutral task envelope: task ID, project, objective, scoped paths, allowed capabilities, context references, timeout, result format and approval requirements.
- Implement one worker adapter at a time, starting with the most reliable CLI.
- Dispatch only through an explicit allowlisted executable and structured arguments; no arbitrary command strings from model output.
- Capture progress, completion, errors and cancellation through the existing lifecycle reporter.
- Require a human approval for write-capable or externally visible actions.

### Phase D — Canonical capability registry
- Record MCP servers and local APIs in one machine-readable registry.
- Include per-host transport/config adapters and a health-check command for each server.
- Reconcile host configurations from the registry without overwriting unrelated settings.
- Track installed, configured, authenticated and tested as separate states.

### Phase E — End-to-end acceptance
- One task initiated in JARVIS and delegated to Claude Code.
- One task delegated to Gemini CLI.
- One visual task delegated to Antigravity.
- All workers use the same reviewed skill source and project instructions.
- All workers appear correctly in the lifecycle dashboard.
- A write action pauses for approval and resumes only after the owner decides.
- Secrets, prompts and raw tool outputs never enter the status ledger.

## 7. Definition of done

The device setup is complete only when:
- JARVIS can plan and route a task to the correct internal or external specialist.
- Each external agent can access its approved shared capabilities without duplicate or conflicting configuration.
- Project context and resource versions are consistent across agents.
- Permissions are enforced at execution time, not merely described in prompts.
- The owner can see task status and failures centrally.
- The end-to-end acceptance scenarios pass on the actual Windows device.
