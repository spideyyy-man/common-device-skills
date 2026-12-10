# Agent compatibility and skill loading

## Claude Code
Claude Code loads global user skills from `%USERPROFILE%\.claude\skills` and project skills from `.claude\skills`. It does not currently treat `.agents\skills` as its standard native global skill directory. The Claude adapter must therefore keep the Claude directory populated from the canonical shared library. Preserve Claude-specific GSD skills and installed plugin skills.

## Gemini CLI
Gemini CLI discovers Agent Skills in `%USERPROFILE%\.gemini\skills` and the portable `%USERPROFILE%\.agents\skills` directory. The latter is the preferred shared location. Avoid keeping duplicate versions in both directories because Gemini reports skill conflicts and chooses one copy. Workspace/project skills and MCP servers are skipped when a workspace is untrusted.

## ChatGPT
The current ChatGPT Go environment does not provide a native local SKILL.md discovery directory or custom MCP-server registration. ChatGPT can read specific local skill files and repository material through an available connected device/file tool, but that is on-demand retrieval—not automatic skill execution or background synchronization. This resource layer keeps a machine-readable index and direct paths for that workflow. Do not claim parity with Claude/Gemini native skill loading.

## Shared contract
All three agents should use:
- the same skill source/version where the skill is portable;
- the same project-specific instructions and engineering standards;
- the same MCP/provider endpoints only where that agent supports the required transport and authentication;
- separate adapter/config files where agent-specific behavior differs.

Portable Agent Skills are not enough to share a skill that depends on host-specific hooks, commands, slash commands, subagents, or MCP tool names. Those require an adapter or equivalent workflow for each host.
