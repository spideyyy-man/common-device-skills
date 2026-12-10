External Worker Dispatch — Stage 1 Prototype

Versioned envelope schema and fail-closed policy checks for future JARVIS integration. This isolated prototype validates dispatch intent only.

Scope: runtime allowlist; READ/PROPOSE-only capability; explicit owner approval; hosted-provider egress acknowledgement; path traversal and symlink escape checks; sensitive path denial; file ownership; network allowlists; timeout and result-size caps.

Not implemented: JARVIS ToolRegistry integration, subprocess launch, adapter lifecycle, project writes, test/build commands, multi-worker scheduling, automatic approval or trust elevation.

Kept outside the dirty JARVIS main worktree and the existing in-progress jarvis-stage1 worktree. Integration waits until JARVIS owners finish and a clean baseline is available.

Run tests: py -3 -m unittest -v test_policy.py
