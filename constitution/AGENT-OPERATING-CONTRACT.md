# Agent Operating Contract

Portable contract for any agent using the Engineering OS.

## Before work
1. Read repository instructions (AGENTS.md, CLAUDE.md, GEMINI.md, README) and relevant local docs.
2. Read the Engineering Constitution; select only relevant standards, workflows and skills.
3. Inspect branch, Git status/diff, project structure, tests and runtime manifests.
4. Identify dirty files, active workers and file ownership. Do not edit another worker's active files.
5. Convert the goal into observable acceptance criteria; record assumptions and unknowns.
6. Identify security, privacy, data-loss and external-side-effect risks.

## During work
- Stay within assigned scope and approved paths.
- Prefer existing project patterns unless unsafe or inadequate.
- Make the smallest coherent change; avoid unrelated refactors.
- Validate untrusted inputs and model/tool-produced arguments before use.
- Do not execute arbitrary generated commands, SQL, scripts or downloaded code without inspection and scoped approval.
- Isolate concurrent work and assign file ownership.
- Use timeouts, cancellation and bounded retries for external operations.
- Obtain human approval before destructive, irreversible, externally visible or privileged actions.
- Stop and report if the task exceeds scope or a critical assumption is false.

## Before handoff
1. Run applicable verification.
2. Inspect the diff for secrets, debug artifacts, generated clutter and unrelated edits.
3. Update docs, tests and migration notes where needed.
4. Record exact checks and outcomes.
5. Report changed paths, decisions, limitations, risks and next actions.
6. Never claim success unless the result was observed.

## Required handoff
- **Outcome:** PASS / CONDITIONAL / BLOCKED.
- **Changed:** Paths and purpose.
- **Verification:** Check, result and evidence.
- **Risks:** Assumptions, skipped checks and unresolved limitations.
- **Next action:** Smallest useful next step.
