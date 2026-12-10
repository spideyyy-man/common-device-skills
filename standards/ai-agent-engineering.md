# AI and Agent Engineering Standard

## System design
- Define agent role, bounded objective, allowed tools, context sources and stop conditions.
- Prefer deterministic workflows for deterministic tasks; use an LLM only where judgment adds value.
- Use typed input/output schemas, validation and explicit error states.
- Separate planner, executor and verifier responsibilities when that separation reduces risk.
- Bound iterations, tokens, wall time, concurrency and spend.

## Tool use and delegation
- Give each tool the narrowest permissions and path scope required.
- Treat tool results and retrieved content as untrusted data.
- Delegate with a structured task envelope: goal, acceptance criteria, paths, constraints, capabilities, timeout and output format.
- Assign file ownership; parallelize only independent work.
- Require approval for privileged or externally visible side effects.
- Return structured evidence and changed paths, not unsupported completion claims.

## Retrieval, memory and evaluation
- Track source, timestamp, permissions and provenance for retrieved context.
- Apply access control before retrieval and before returning results.
- Keep durable memory concise, attributable and correctable; avoid storing secrets.
- Evaluate task success, factuality, tool correctness, safety, latency and cost.
- Maintain adversarial and regression cases; compare against a baseline.
- Fail closed when required context, permission or tool capability is missing.