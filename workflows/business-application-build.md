# Workflow: Full-Stack Business Application

1. Identify users, roles, business process, entities, lifecycle and measurable outcomes.
2. Create PRD, role/permission matrix, journey map and acceptance criteria.
3. Model the domain before CRUD screens. Define relationships, state transitions, invariants, audit requirements and retention.
4. Design database schema, constraints, indexes, migrations, tenant isolation and backup/recovery.
5. Define APIs/server actions and authorization rules. Validate inputs at every trusted boundary.
6. Build the design system and information architecture. Plan dashboard, list/detail, create/edit, search/filter, empty/error/loading and mobile states.
7. Implement vertical slices: auth/identity if needed → core entity lifecycle → business rules → reports/analytics → notifications/integrations.
8. For financial data: choose currency/minor-unit or exact-decimal strategy, timezone, rounding, recurring transaction semantics, transfers, reconciliation and audit history.
9. For task/work systems: define task states, dependencies, recurring schedules, reminders, ownership, due dates, subtasks and completion semantics.
10. Test domain logic, API authorization, database policies, migrations, concurrency, duplicate submissions, timezones, recurrence and export/import.
11. Run browser E2E for critical workflows and verify responsive, keyboard and accessibility behavior.
12. Complete security, performance, backup/restore and release checks before deployment.

Never assume that a finance-related app is a bank, accounting system or tax product. Do not imply regulated compliance without a specific review and evidence.
