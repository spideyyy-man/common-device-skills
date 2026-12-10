# Capability Pack: Product Quality and Release

## Trigger
Use before declaring any new product, substantial feature or website complete.

## Independent review
The reviewer should not simply repeat the implementation agent's self-assessment. Inspect the actual diff, running application, browser behavior, test output, database policies and production configuration.

## Review dimensions
- Product clarity and acceptance coverage.
- Visual craft, consistency, content hierarchy and interaction feedback.
- Mobile/responsive behavior and real input methods.
- Accessibility, keyboard navigation, focus and reduced motion.
- Domain logic, data integrity, concurrency and tenant isolation.
- Security, secret handling and dependency risk.
- Browser console/network errors and runtime stability.
- Performance, bundle/asset sizes and Core Web Vitals where measurable.
- Deployment, monitoring, backup/restore and rollback.

## Evidence
Use Playwright user-visible behavior tests; capture screenshots for visual states; use Lighthouse or equivalent for performance/a11y/SEO diagnostics; use database/security checks appropriate to the stack; record exact commands, environment, result and limitations.

## Release decision
- PASS: all critical gates pass with evidence.
- CONDITIONAL: no critical failure, but named non-blocking items remain.
- BLOCK: critical user journey, data integrity, security, accessibility or release requirement is unmet.

Never represent automated scans as proof of full accessibility conformance or complete security. Use WCAG 2.2 AA as a target and OWASP ASVS as a verifiable security control framework. Deployment requires explicit authorization.
