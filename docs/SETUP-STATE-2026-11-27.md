# Shared AI Engineering Resource Layer — Verified State

**Last checked:** 2026-11-27  
**Device:** HYATT-ADMIN (Windows 11)  
**Owner profile:** GOD

This document records only items checked on the device. A cloned repository is not described as an installed application.

## Shared skills and source catalog

- Canonical portable skill root: `C:\Users\GOD\.agents\skills`
- Claude global skill root: `C:\Users\GOD\.claude\skills`
- Existing index baseline: 717 `SKILL.md` files across 359 unique skill names; refresh the index after future imports.
- Preserved the distinct workspace-level `ui-ux-pro-max` variation instead of flattening it.
- Source vault: `D:\spideyy\_engineering-os\repos` — 33 cloned source repositories, plus three pre-existing local repositories catalogued separately.
- Source registry: `registry\repository-catalog.md` and `registry\repository-catalog.json`.

## Installed and verified applications / runtimes

| Component | Verified state |
|---|---|
| OpenJarvis | Installed in isolated venv; Ollama provider/model set; `jarvis doctor --json` passed the provider check |
| T3 Code | Installed, version 0.1.12; full application workflow not yet exercised |
| Agent Browser | CLI 0.44.0; `doctor` passed 9 checks; system Chrome fallback works |
| Blender | Version 5.3.0; MCP add-on installed and enabled; GUI opened for runtime verification |
| FFmpeg | Version 9.0.2; full FFmpeg skill installed; MCP server connected |
| CodeBurn | Version 0.9.28; launcher pinned to Node 24.22.3; MCP connects |
| Chrome DevTools MCP | Local package installed; MCP server connects |
| GitHub MCP | Official `github/github-mcp-server` Windows binary v2.3.0 installed; SHA-256 checked against the publisher's checksum file |
| GSD Core | Version 1.23.0 installed globally for Claude Code and Antigravity |

## GSD Core

### Claude Code

- GSD Core version marker: `C:\Users\GOD\.claude\gsd-core\VERSION` = `1.23.0`
- 73 command/workflow files and 22 agent files verified.
- 23 skills, bundled hooks, and hook helper files installed.
- Existing statusline preserved; installer skipped replacing it.
- Restart Claude Code before using the new `/gsd-*` commands.

### Antigravity

- GSD Core version marker: `C:\Users\GOD\.gemini\antigravity\gsd-core\VERSION` = `1.23.0`
- 72 GSD skills, workflow assets, agents, hooks, permissions and GSD MCP companion installed.
- The existing 28 motion/video skills under `~\.gemini\antigravity\skills` were preserved.
- GSD companion launcher pins Node 24.22.3 because GSD Core declares Node >=24.
- Restart Antigravity before using the new `/gsd-*` workflows.

### Gemini CLI

- Gemini CLI version checked: 0.71.1.
- Gemini remains configured with the shared skills and its native MCP integrations.
- GSD Core 1.23.0's current installer code does not install a Gemini CLI runtime target; Antigravity is the supported GSD runtime used here. Do not force the retired `--gemini` selector.

## MCP health checks

### Claude Code — last complete `claude mcp list`

**Connected:** GitHub (local official server), Agent Browser, Blender, FFmpeg skill, CodeBurn, Chrome DevTools, Context7.

**Needs user authentication:** Supabase, Vercel, Neon.

GitHub uses the existing active GitHub CLI login at runtime through `gh auth token`. The token is not written into the MCP configuration or this document.

### Gemini CLI — last complete `gemini mcp list`

**Connected:** Neon, Context7, Gemini API docs, GitHub (local official server), Agent Browser, Blender, FFmpeg skill, CodeBurn, Chrome DevTools.

**Needs user authentication:** Supabase and Vercel.

**Intermittent / optional:** Playwright MCP has not been stable in the last health checks. Agent Browser is connected and covers the core browser-automation requirement; Playwright should be revisited separately.

Blender's MCP add-on is configured for loopback only (`127.0.0.1`) and safe mode. Keep Blender open while asking an agent to operate a scene.

## OAuth actions still required from the account owner

These require the account owner to approve the provider's official consent page. Do not paste passwords, OAuth codes, PATs, or API keys into chat.

1. In the Gemini CLI terminal, run `/mcp auth supabase`, approve the browser consent, then run `/mcp auth vercel` and approve it.
2. In Claude Code, run `/mcp`; authenticate the Supabase, Vercel and Neon entries marked as needing authentication.
3. Re-run `gemini mcp list` and `claude mcp list` to verify the authenticated status.

Interactive terminal launchers are in `bin\open-gemini-auth.cmd` and `bin\open-claude-auth.cmd`. They open the CLI in `D:\spideyy`.

## ChatGPT bridge boundary

ChatGPT can work with device files through the connected device integration and can use separately connected account apps. It does not automatically import every local `SKILL.md` or local MCP server as an always-on ChatGPT tool. Use the registry and bridge documentation for on-demand retrieval; do not claim that Claude/Gemini MCP registrations automatically become ChatGPT tools.

## Safety backups

- GSD pre-install snapshot: `backups\gsd-preinstall-20261127`
- Gemini settings snapshots are saved in `backups\gemini-settings-*.json`.
- Antigravity MCP config snapshot is saved in `backups\antigravity-mcp-before-node24-*.json`.

Keep these backups until the next successful restart-and-use test.

## Post-review reconciliation — 2026-11-27

### Saved Claude user MCP registry

A backup was saved to `backups\claude-json-before-mcp-launcher-repair-20261127-081608.json`.
The `mcpServers` object contains 8 unique user-level entries; no duplicate names were found.

The following Windows launchers were normalized to use `C:\Windows\System32\cmd.exe /d /s /c` so batch wrappers are launched through the Windows command interpreter:
- `blender` → `bin\blender-mcp.cmd`
- `codeburn` → `bin\codeburn.cmd mcp`
- `github` → `bin\github-mcp-server.cmd`
- `ffmpeg-skill` now uses the explicit `C:\Python313\python.exe` interpreter

A fresh `claude mcp list` health check completed after this repair and reported all 7 local servers other than Supabase as connected. Supabase remained at `Needs authentication`.

### Vercel plugin and scope error

- Updated `vercel-plugin@vercel` from version `0.56.0` to `0.57.0`.
- Its bundled MCP URL remains the official `https://mcp.vercel.com`.
- The previous `invalid_scope` failure no longer appeared on the subsequent health check; Vercel was reported as `Needs authentication`.
- The new OAuth attempt used Vercel's Client ID Metadata Document client identifier and reached `Waiting for authorization`.

### Auth-context reconciliation

These are different connection contexts, not duplicate entries in the same `mcpServers` object:
- Claude Code user MCPs in `C:\Users\GOD\.claude.json`
- Marketplace plugin MCPs such as `plugin:vercel:vercel` and `plugin:neon:neon`
- Claude.ai hosted connectors such as `claude.ai Vercel` and `claude.ai Supabase`

Do not remove the Claude.ai connectors to resolve local Claude Code status; they are separate integrations. The Vercel plugin is retained because it supplies 40 Vercel skills and hooks in addition to its MCP server.

### OAuth attempts currently awaiting account-owner consent

Windows Terminal launchers were created:
- `bin\auth-supabase.cmd`
- `bin\auth-vercel.cmd`

Both native login attempts reached the callback-wait state:
- Supabase: `Waiting for authorization` with project/org/database/functions/environment/storage read/write scopes requested by the hosted server.
- Vercel: `Waiting for authorization` with `openid offline_access` scopes and resource `https://mcp.vercel.com/`.

The pending approval pages were opened in the device's default browser. No consent was granted by the automation. The account owner must review the requested access and approve each provider. After approval, rerun `claude mcp list` and confirm Supabase and `plugin:vercel:vercel` are connected. Keep OAuth links and state values private; do not copy them into chat or project files.

## Hybrid orchestration reconciliation — 2026-11-27

- Confirmed the intended architecture is hybrid: JARVIS as the local orchestration authority; Claude Code, Gemini CLI, Antigravity and Codex as specialized worker runtimes; `_engineering-os` as the shared skills/source registry; local MCP servers as shared capabilities through explicit per-host adapters; and Agent Control Plane as lifecycle/status observability.
- Created `docs\DEVICE-AGENT-ARCHITECTURE.md` and linked it from the resource-layer README. It records verified states, trust boundaries, implementation phases and acceptance criteria.
- JARVIS process was present and `http://127.0.0.1:8765/health` returned HTTP 200. This proves the service responds, not that its model provider is healthy.
- Agent Control Plane returned live status; OpenWA was connected/ready and owner self-chat identity was verified. Ollama was reported unavailable by the control-plane snapshot / timed out during the health probe; model-backed orchestration still needs a doctor + tool-call test.
- JARVIS repository has existing uncommitted changes (`CLAUDE.md`, desktop/voice files and tests, plus new agent/test files). Preserve them; do not reset or overwrite this work.
- External dispatch from JARVIS to Claude/Gemini/Antigravity is not yet implemented. This is the major architecture gap after MCP authentication and local-model health are resolved.
- Current active task: `85f7d6b523fa4768bc20e124ca47e505` (ChatGPT, Spideyy Engineering OS).
### Model-resource check correction — 2026-11-27

- `ollama list` and `ollama ps` both completed successfully. `jarvis-model` was loaded (3.9 GB reported by Ollama, 100% CPU) with approximately 0.85 GB free RAM out of 15.69 GB.
- The earlier control-plane HTTP probe timed out and reported Ollama unavailable; this is not evidence that Ollama is stopped. The local model was loaded but the machine was under heavy CPU/memory pressure.
- Deferred JARVIS doctor/model tool-call probing until the machine has more free memory and CPU headroom. Do not load another model or run a heavy diagnostic now.
- JARVIS `/api/health` returned `{"ok":true}`. This verifies API liveness only, not model tool-calling quality.

### MCP registry reconciliation — 2026-11-27

- Audited host registration files without printing command arguments or environment values.
- Claude Code user config: 8 unique MCP entries (agent-browser, blender, chrome-devtools, codeburn, context7, ffmpeg-skill, github, supabase).
- Gemini CLI user settings: 12 MCP entries (Neon, Context7, Gemini API docs, Playwright, GitHub, Supabase, Vercel, Agent Browser, Blender, FFmpeg skill, CodeBurn, Chrome DevTools).
- Antigravity app MCP config: GSD companion only. Built-in agent/browser capabilities are separate from this file.
- A secondary Gemini config file also declares Neon and Chrome DevTools. Its active consumer/merge behavior is not established; do not merge or delete it until verified.
- Created `registry\mcp-catalog.json` with 13 unique server identities, per-host configuration and last-recorded health/auth states. JSON validation passed.
- Created `scripts\audit-mcp-configs.py` and a PowerShell launcher. The audit prints only server names, transport, executable basename or endpoint hostname; it does not print args, environment values or credentials.


### Engineering quality foundation — 2026-11-27

- Added `docs/ENGINEERING-QUALITY-PLAYBOOK.md` covering coding habits, backend/API design, architecture/reliability, UI/UX, security, AI-agent engineering, testing and Git collaboration.
- Added `docs/PROJECT-QUALITY-GATE.md` as a pre-merge/release checklist with PASS / CONDITIONAL / BLOCK outcomes.
- Linked both documents from the shared Engineering OS README.
- Updated the device-wide `agent_instruction.md` so substantive software, backend, system, AI-agent and UI tasks must follow the playbook and quality gate, adapted to the project's stack.
- These are shared engineering standards only. No JARVIS source files were changed; preserve Claude's active JARVIS work.


### Skill library audit and curation — 2026-11-27

- Audited live skill roots using `scripts\audit-skill-library.ps1`; generated `registry\skills-audit.json` and `registry\skills-audit.md`.
- Live counts: 430 canonical portable skills under `%USERPROFILE%\.agents\skills`; 381 Claude global skills under `%USERPROFILE%\.claude\skills`.
- All 381 Claude skill names have canonical counterparts and their SHA-256 hashes match. No exact duplicate-content groups were found in the canonical root. No missing name/description frontmatter or folder/name mismatches were found.
- Ten skill descriptions exceed the Agent Skills 1,024-character metadata limit; `claude-drawing` is the largest at 66,594 characters. Keep full guidance in body/reference files; remediate metadata only after behavior tests and backup.
- 49 canonical GSD-prefixed entries are absent from Claude's global skills root. Claude has GSD Core 1.23.0 separately and selected GSD wrappers; do not blanket-copy or merge until native discovery is mapped.
- Gemini's portable shared root is `.agents\skills`; no separate `.gemini\skills` directory was found. Antigravity's 28 native motion/video skill folders remain separate and should be preserved.
- The previous `registry\skills-index.json` counts (863 files / 432 names) are stale. Current live audit is 430 canonical / 381 Claude.
- Created `docs\SKILL-LIBRARY-CURATION-PLAN.md` with core engineering pack, frontend/design routing, AI/agent pack, AI3DWorld/3D pipeline, metadata remediation and behavioral evaluation plan.
- No installed skill was edited, moved, deleted, copied or installed during this audit.
### Backend/system engineering upgrade assessment — 2026-11-27

- Corrected the initial gap assessment: backend standards already exist in C:\Users\GOD\.gemini\standards\backend.md, database.md, and testing.md, alongside shared fullstack-production-engineering and production-architecture skills.
- Identified portability/discoverability gap: the shared full-stack skill references Gemini-specific ~/.gemini/standards/*.md paths. Other runtimes may not resolve these standards consistently.
- Created docs\BACKEND-ENGINEERING-UPGRADE.md with five baseline evaluation scenarios (API tenant boundaries, schema/migrations, auth/security, backend tests, reliability), scoring rubric, and RED-GREEN-REFACTOR deployment gate.
- Read writing-skills authoring protocol: no new or edited skill without a failing baseline scenario first. Claude is currently busy on JARVIS and multiple Claude/Antigravity processes are active; do not launch competing agent tests or modify JARVIS. Baseline runs are pending an idle host.
- No backend skill files or Gemini standards were modified. No new skill has been installed or synchronized.


### Backend benchmark preparation — resumed 2026-11-27

- Created `benchmarks\backend-baseline\README.md` with five scenario prompts (API/tenant authorization, schema/migrations, auth review, backend testing, reliability), execution safety rules and evidence template.
- Verified JARVIS worktree status without modifying it: `backend/jarvis/api.py`, `backend/jarvis/listen.py`, `backend/jarvis/workspace.py` modified; `AGENTS.md` untracked. These remain Claude-owned; do not touch.
- Live snapshot: Claude CLI and Antigravity processes remain active; available RAM approximately 1.22 GB of 15.69 GB; Ollama model server remains resident.
- Baseline agent execution deferred until UI work is complete and resource headroom is adequate. No baseline run, skill edits, Gemini standard edits or host synchronization performed.


## Engineering OS phases 1–4 continuation — 2026-11-29

Portable operating layer expanded under `_engineering-os`: backend/API, database, frontend UX, testing/verification, architecture/reliability, security/privacy, AI-agent and Git collaboration standards; project-intake, implementation, review/release, incident/recovery and agent-delegation workflows; skill-host activation matrix, agent capability map, resource index; project brief, ADR, task envelope, test report, handoff and incident templates. See `docs/PHASE-1-4-TRACKER.md`.

The existing backend benchmark pack and skill audit were preserved. No installed skills, host-native standards, JARVIS core or Claude-owned dirty files were modified. Backend API standard write was confirmed successful. Behavioral evaluations and cross-host activation remain NOT RUN/BLOCKED until the UI work is finished and machine memory headroom is safe. Phase 5 remains out of scope.


## Phase 1–4 live verification update — 2026-11-29

- Rebuilt `registry/skills-index.json` from live host roots: 815 SKILL.md files, 432 unique names, 2 cross-location conflicts.
- Refreshed `registry/skills-audit.json/.md`: 430 canonical skills, 381 Claude global skills, 381 hash-identical counterparts, 0 invalid frontmatter, 0 folder/name mismatches, 0 canonical duplicate-content groups, 2 over-limit descriptions (`claude-api` 1,068 chars; `claude-drawing` 66,594 chars).
- Conflicts preserved: workspace `ui-ux-pro-max` differs from shared/global; workspace `local-image` Claude/Agents copies differ. `graphify` is workspace-only. No skill copies were changed.
- Added reproducible Python index, audit and static-validation scripts. Static validation passed: 35 required files/scripts/reports present and non-empty; index consistency and audit invariants passed.
- Behavioral tests remain BLOCKED, not passed. Latest memory check: 0.45 GiB available of 15.69 GiB (97.2% used), with multiple Claude processes, Antigravity and Ollama running. Do not launch more agent workloads until an idle/safe memory window is verified.
- Phase 5 remains excluded. JARVIS core, active Claude-owned files, installed skills and host-native configuration remain untouched.


Strict skill metadata validation also completed on 2026-11-29 using PyYAML: 428/430 canonical frontmatter records parse; two errors are recorded in `registry/skill-frontmatter-yaml-validation.md` (`claude-drawing` invalid control character/encoding, `scroll-reveal-libraries` unquoted colon in description). Both remain untouched pending backup and host discovery tests. Static validator now checks 38 files/scripts/reports plus index/audit consistency and strict YAML coverage; final run PASS. The live memory check still showed 0.45 GiB available, so agent behavioral tests remain BLOCKED.
