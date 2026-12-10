# Git and Multi-Agent Collaboration Standard

## Before editing
- Inspect repository instructions, branch, status, diff, remotes and recent history.
- Identify uncommitted work and active worker ownership before touching files.
- Never assume a clean tree or that another agent's changes are disposable.
- Define task scope and file ownership; use worktrees for genuinely parallel edits.

## Change discipline
- Keep changes small, cohesive and reviewable.
- Do not overwrite, reset, stash, rebase or clean another worker's work without explicit coordination.
- Avoid generated artifacts, local secrets and unrelated formatting churn.
- Use meaningful commits only when requested or established by project convention.
- Do not force-push or rewrite shared history without explicit approval.

## Review and handoff
- Inspect the complete diff and staged content for secrets and scope creep.
- Run tests relevant to changed paths and report exact results.
- Resolve conflicts deliberately; preserve both intent and evidence.
- Handoff includes branch, changed paths, verification, known risks and next action.
- Leave the worktree in a documented, recoverable state.