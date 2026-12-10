# Workflow: Immersive 3D Website

1. Confirm the product purpose: marketing story, house/property walkthrough, configurator, portfolio, visualization or game-like experience.
2. Choose the interaction model: guided scroll, orbit, first-person, room-to-room teleport, hotspot navigation or hybrid.
3. Define fallback: meaningful HTML experience when WebGL is unavailable, disabled, slow or reduced-motion is requested.
4. Design the page around content first: title, purpose, controls, scene loading, help, room/scene selector and fallback content.
5. Plan scene graph and coordinate system. For architecture: floor plan, dimensions, rooms, portals, collision, camera height, navigation mesh or simple bounds.
6. Audit or create assets. Confirm license, attribution, geometry, pivots, scale, materials, textures, animations and GLB export.
7. Implement lazy-loaded scene, suspense/loading progress, error/retry, camera controls, input abstraction and accessible HTML overlays.
8. Optimize scene: compressed assets, texture budgets, LOD/instancing, bounded DPR, controlled shadows and post-processing.
9. Verify desktop mouse/keyboard, touch/mobile, resize/orientation, reduced motion, keyboard focus, failed asset load, WebGL failure and low-end device fallback.
10. Capture evidence: desktop/mobile screenshots, short walkthrough capture, asset size, initial load, frame-time/FPS and test results.
11. Run independent critique for spatial comfort, navigation clarity, scene composition, performance and accessibility; fix and retest.

Do not ship a decorative 3D canvas with no useful purpose, no exit path, or no non-3D access to essential content.
