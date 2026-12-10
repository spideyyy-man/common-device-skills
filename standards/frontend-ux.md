# Frontend and Product UX Standard

## Product behavior
- Translate requirements into user journeys, states and acceptance criteria before styling.
- Define loading, empty, success, error, offline and permission-denied states.
- Keep navigation, terminology and interaction patterns consistent.
- Prefer progressive disclosure and simple flows over decorative complexity.

## Implementation
- Reuse the project's design system and components; do not introduce a second system casually.
- Separate server state, local UI state and URL/shareable state.
- Validate forms on client for usability and on server for trust.
- Handle async cancellation, stale responses, retries and optimistic-update rollback.
- Avoid unnecessary dependencies, global state and oversized client bundles.

## Accessibility and responsive behavior
- Use semantic HTML, keyboard-operable controls, visible focus and meaningful labels.
- Provide accessible names, status announcements and useful validation messages.
- Respect reduced-motion preferences, contrast and zoom.
- Test narrow, medium and wide viewports; avoid fixed-width assumptions.
- Do not communicate status by color alone.

## Verification
- Exercise real interactions in a browser, not only static screenshots.
- Test keyboard-only navigation, form errors, empty/loading states and responsive layouts.
- Check console/network errors and critical performance regressions.
- Capture known limitations and browser/device coverage in the handoff.