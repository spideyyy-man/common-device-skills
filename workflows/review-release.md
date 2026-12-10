# Workflow: Review and Release

## Review gate
- Confirm acceptance criteria and scope.
- Inspect branch, full diff, dependency changes and generated files.
- Check authorization, validation, secrets, privacy and data integrity.
- Verify tests and record exact commands/results.
- Check accessibility, responsive behavior and failure states when UI changes.
- Review migrations, configuration, compatibility and rollback.

## Release gate
- Confirm authorized environment and release owner.
- Verify backups and migration sequencing where data changes.
- Confirm secrets/configuration are injected securely.
- Use staged rollout/feature flags when appropriate.
- Smoke-test critical paths and observe logs/metrics.
- Stop or roll back on defined failure thresholds.
- Record release identifier, evidence, incidents and follow-up work.

Deployment, publication and external communication require explicit authorization.