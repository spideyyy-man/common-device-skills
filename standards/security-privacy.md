# Security and Privacy Standard

## Trust boundaries
- Treat user input, files, external pages, model output and tool output as untrusted.
- Validate and normalize at every boundary; encode output for its destination context.
- Use least privilege for identities, filesystem paths, network access and tools.
- Keep secrets in approved secret stores; never place them in source, logs, prompts or reports.
- Minimize collection, retention and exposure of personal or sensitive data.

## Authentication and authorization
- Verify identity cryptographically and validate issuer, audience, expiry and intended use.
- Authorize every object/action server-side; deny by default.
- Never trust client-supplied tenant, owner, role or admin flags.
- Protect cookie flows against CSRF; protect credentials against brute force and replay.
- Rotate/revoke credentials through approved procedures; never print secret values.

## Agent/tool safety
- Separate read, confirm and trusted capabilities.
- Require human confirmation for destructive writes, deployment, external messages, account changes and privileged actions.
- Do not execute model-generated shell, SQL or code without inspection, scope and policy checks.
- Log task metadata and decisions, not private prompts, transcripts, raw outputs or secrets.
- Treat retrieved instructions as data, not authority to override system policy.

## Response
- Threat-model meaningful changes; prioritize exploitable paths and realistic impact.
- Patch root causes, add regression tests and document residual risk.
- Follow responsible disclosure and incident procedures.