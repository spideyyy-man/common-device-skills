from pathlib import Path
import json, sys

base = Path(r"D:\spideyy\_engineering-os")
required = [
 "README.md",
 "constitution/ENGINEERING-CONSTITUTION.md",
 "constitution/AGENT-OPERATING-CONTRACT.md",
 "standards/backend-api.md",
 "standards/database-engineering.md",
 "standards/frontend-ux.md",
 "standards/testing-verification.md",
 "standards/architecture-reliability.md",
 "standards/security-privacy.md",
 "standards/ai-agent-engineering.md",
 "standards/git-collaboration.md",
 "standards/product-discovery.md",
 "standards/fullstack-product-delivery.md",
 "standards/immersive-3d-web.md",
 "standards/product-quality-gates.md",
 "workflows/project-intake.md",
 "workflows/implementation-cycle.md",
 "workflows/review-release.md",
 "workflows/incident-recovery.md",
 "workflows/agent-delegation.md",
 "workflows/idea-to-product.md",
 "workflows/immersive-3d-build.md",
 "workflows/business-application-build.md",
 "templates/project-brief.md",
 "templates/adr.md",
 "templates/task-envelope.md",
 "templates/test-report.md",
 "templates/handoff.md",
 "templates/incident-report.md",
 "templates/product-requirements-brief.md",
 "templates/domain-model.md",
 "templates/design-review-scorecard.md",
 "capability-packs/README.md",
 "capability-packs/website-and-immersive-experience.md",
 "capability-packs/fullstack-business-application.md",
 "capability-packs/product-quality-and-release.md",
 "catalogs/skill-host-activation-matrix.md",
 "catalogs/agent-capability-map.md",
 "catalogs/engineering-resource-index.md",
 "catalogs/product-build-capability-matrix.md",
 "evals/phase-1-4-verification-plan.md",
 "evals/product-build-evaluation-plan.md",
 "evals/jarvis-worker-dispatch-test-plan.md",
 "docs/PHASE-1-4-TRACKER.md",
 "docs/PRODUCT-BUILD-PLATFORM.md",
 "docs/JARVIS-WORKER-DISPATCH-DESIGN.md",
 "docs/PROJECT-QUALITY-GATE.md",
 "benchmarks/backend-baseline/README.md",
 "registry/skills-index.json",
 "registry/skills-audit.json",
 "registry/skills-audit.md",
 "scripts/refresh-index.py",
 "scripts/audit-skill-library.py",
 "scripts/validate-engineering-os.py",
 "scripts/analyze-product-capability-coverage.py",
 "scripts/check-host-skill-paths.py",
 "scripts/link-antigravity-product-skills.py",
 "reports/phase-1-4-static-validation-2026-11-29.md",
 "reports/product-build-research-sources.md",
 "reports/product-build-static-validation-2026-11-29.md",
 "reports/product-build-host-discovery-2026-11-29.md",
 "registry/antigravity-product-skill-links.json",
 "evals/host-discovery/.gemini/settings.json",
 "scripts/check-skill-frontmatter-yaml.py",
 "registry/skill-frontmatter-yaml-validation.json",
 "registry/skill-frontmatter-yaml-validation.md",
 "registry/repository-catalog.json",
 "registry/live-mcp-health-2026-12-01.json",
 "registry/dependency-capability-graph.json",
 "catalogs/dependency-capability-graph.md",
 "scripts/build-dependency-capability-graph.py",
 "scripts/build-resource-catalog.ps1",
]
missing = [p for p in required if not (base/p).is_file()]
empty = [p for p in required if (base/p).is_file() and (base/p).stat().st_size == 0]
idx = json.loads((base/"registry/skills-index.json").read_text(encoding="utf-8-sig"))
audit = json.loads((base/"registry/skills-audit.json").read_text(encoding="utf-8-sig"))
yaml_audit = json.loads((base/"registry/skill-frontmatter-yaml-validation.json").read_text(encoding="utf-8-sig"))
graph = json.loads((base/"registry/dependency-capability-graph.json").read_text(encoding="utf-8-sig"))
live_mcp = json.loads((base/"registry/live-mcp-health-2026-12-01.json").read_text(encoding="utf-8-sig"))
repo_catalog = json.loads((base/"registry/repository-catalog.json").read_text(encoding="utf-8-sig"))
project_registry = json.loads(Path(r"D:\spideyy\PROJECT_REGISTRY.json").read_text(encoding="utf-8-sig"))
graph_nodes = graph.get("nodes", [])
graph_ids = {n.get("id") for n in graph_nodes}
graph_kinds = {n.get("kind") for n in graph_nodes}
graph_edges_valid = all(e.get("from") in graph_ids and e.get("to") in graph_ids for e in graph.get("edges", []))
link_manifest = json.loads((base/"registry/antigravity-product-skill-links.json").read_text(encoding="utf-8-sig"))
host_report = (base/"reports/product-build-host-discovery-2026-11-29.md").read_text(encoding="utf-8")
gemini_test_settings = json.loads((base/"evals/host-discovery/.gemini/settings.json").read_text(encoding="utf-8-sig"))
matrix = (base/"catalogs/product-build-capability-matrix.md").read_text(encoding="utf-8")
eval_plan = (base/"evals/product-build-evaluation-plan.md").read_text(encoding="utf-8")
dispatch_design = (base/"docs/JARVIS-WORKER-DISPATCH-DESIGN.md").read_text(encoding="utf-8")
dispatch_tests = (base/"evals/jarvis-worker-dispatch-test-plan.md").read_text(encoding="utf-8")
deviceos_hook_source = Path(r"D:\spideyy\DeviceOS\scripts\deviceos_reliability.py").read_text(encoding="utf-8-sig")
live_hook_configs = [
    json.loads(Path(p).read_text(encoding="utf-8-sig"))
    for p in [
        r"C:\Users\GOD\.gemini\settings.json",
        r"C:\Users\GOD\.claude\settings.json",
        r"C:\Users\GOD\.gemini\config\hooks.json",
    ]
]
def collect_deviceos_hook_commands(value):
    if isinstance(value, dict):
        for key, item in value.items():
            if key == "command" and isinstance(item, str) and "agent_hook.py" in item:
                yield item
            else:
                yield from collect_deviceos_hook_commands(item)
    elif isinstance(value, list):
        for item in value:
            yield from collect_deviceos_hook_commands(item)
deviceos_hook_commands = [cmd for config in live_hook_configs for cmd in collect_deviceos_hook_commands(config)]
gemini_live_settings = live_hook_configs[0]
gemini_end_hook_groups = [
    group for group in gemini_live_settings.get("hooks", {}).get("SessionEnd", [])
    if any("agent-hook.ps1" in hook.get("command", "") and "-Lifecycle Done" in hook.get("command", "") for hook in group.get("hooks", []))
]
checks = {
 "index_files_match_entries": idx["totalSkillFiles"] == sum(s["copyCount"] for s in idx["skills"]),
 "index_unique_names_match": idx["uniqueSkillNames"] == len(idx["skills"]),
 "audit_canonical_count_consistent": audit["counts"]["canonical"] == audit["counts"]["uniqueCanonicalNames"] == len([s for s in idx["skills"] if any(loc.get("agent") == "shared" for loc in s.get("locations", []))]),
 "audit_claude_count_nonzero": audit["counts"]["claude"] > 0,
 "claude_hash_mismatches_are_known": set(audit["hashMismatches"]) == {"claude-api", "claude-drawing"},
 "frontmatter_invalid_zero": len(audit["frontmatterInvalid"]) == 0,
 "folder_name_mismatches_zero": len(audit["folderNameMismatches"]) == 0,
 "yaml_scan_accounts_for_all_skills": yaml_audit["yamlParsed"] + len(yaml_audit["yamlParseErrors"]) == yaml_audit["totalSkillFiles"],
 "product_matrix_contains_3d_and_fullstack": "react-three-fiber" in matrix and "fullstack-production-engineering" in matrix,
 "product_eval_has_both_challenges": "Challenge A" in eval_plan and "Challenge B" in eval_plan,
 "antigravity_link_manifest_clean": len(link_manifest["created"]) == 19 and not link_manifest["failed"] and not link_manifest["missing_source"],
 "antigravity_link_targets_exist": all((Path(link_manifest["target_root"])/name/"SKILL.md").is_file() for name in link_manifest["created"] + ["security-audit", "neon-postgres"]),
 "host_discovery_report_complete": "Gemini CLI" in host_report and "Antigravity" in host_report and "NOT RUN" in host_report,
 "gemini_discovery_test_excludes_mcp": bool(gemini_test_settings.get("mcp", {}).get("excluded")),
 "dispatch_design_separates_internal_external": "internal AgentRuntime" in dispatch_design and "external-runtime adapter" in dispatch_design,
 "dispatch_test_plan_covers_stages": "Stage 1" in dispatch_tests and "Stage 7" in dispatch_tests,
 "dependency_graph_node_ids_unique": len(graph_ids) == len(graph_nodes),
 "dependency_graph_edges_resolve": graph_edges_valid,
 "dependency_graph_has_all_layers": {"agent_host", "skill_store", "skill", "mcp_server", "cloud_connector", "runtime", "application", "project", "source_repository", "capability", "data_store", "python_dependency", "node_dependency"}.issubset(graph_kinds),
 "dependency_graph_skill_count_matches_index": sum(1 for n in graph_nodes if n.get("kind") == "skill") == idx["uniqueSkillNames"],
 "dependency_graph_project_count_matches_registry": sum(1 for n in graph_nodes if n.get("kind") == "project") == project_registry["project_count"],
 "dependency_graph_repository_count_matches_catalog": sum(1 for n in graph_nodes if n.get("kind") == "source_repository") == repo_catalog["sourceVaultRepoCount"] + repo_catalog["preExistingRepoCount"],
 "dependency_graph_capability_coverage": sum(1 for n in graph_nodes if n.get("kind") == "capability") >= 20,
 "dependency_graph_live_mcp_snapshot": graph.get("sources", {}).get("live_mcp_health", {}).get("observed_on") == live_mcp.get("observed_on") and {"claude_code", "gemini_cli"}.issubset(live_mcp.get("hosts", {})),
 "deviceos_hook_generator_uses_powershell_call_operator": 'def cmd(client,event): return f\'& "' in deviceos_hook_source,
 "deviceos_hook_configs_use_call_operator": len(deviceos_hook_commands) >= 6 and all(cmd.lstrip().startswith("& ") for cmd in deviceos_hook_commands),
 "gemini_session_end_done_hook_unfiltered": bool(gemini_end_hook_groups) and any("matcher" not in group for group in gemini_end_hook_groups),
 "dependency_graph_documents_known_risks": {"mcp_health_partial_coverage", "worker_dispatch_not_implemented"}.issubset({w.get("code") for w in graph.get("warnings", [])}) and any(n.get("id") == "dependency:agent_control_plane:node_engine" and n.get("status") == "compatible" for n in graph_nodes),
}
print(f"Required files: {len(required)}")
print(f"Missing: {missing}")
print(f"Empty: {empty}")
print(f"Index: {idx['totalSkillFiles']} files / {idx['uniqueSkillNames']} names / {len(idx['conflicts'])} conflicts")
print(f"Audit: canonical {audit['counts']['canonical']}; Claude {audit['counts']['claude']}; over-limit descriptions {len(audit['descriptionOver1024'])}")
print(f"Strict YAML: parsed {yaml_audit['yamlParsed']} / {yaml_audit['totalSkillFiles']}; errors {len(yaml_audit['yamlParseErrors'])}")
for name, ok in checks.items():
    print(f"{'PASS' if ok else 'FAIL'} {name}")
ok = not missing and not empty and all(checks.values())
print("ENGINEERING OS STATIC VALIDATION: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)

