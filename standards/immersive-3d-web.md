# Immersive 3D Web Engineering Standard

## When to use
Use for 3D product configurators, spatial storytelling, room/house walkthroughs, interactive scenes, WebGL/WebGPU experiences and 3D visualization.

## Stack selection
- In React projects, evaluate React Three Fiber + Three.js + Drei; verify installed versions and peer compatibility before selecting versions.
- For non-React or highly custom rendering, use Three.js directly when justified.
- Treat Blender as an asset-authoring tool; use glTF/GLB as the normal runtime interchange format.
- Choose Spline, Babylon.js, PlayCanvas or other tools only when their interaction model and deployment constraints fit better.
- Do not introduce a 3D engine merely to add decorative motion.

## Experience design
- Define the scene graph, coordinate conventions, camera model, navigation model and interaction vocabulary before implementation.
- For a house walkthrough, specify floor plan, room connectivity, collision boundaries, spawn points, camera height, movement speed, look controls, doors/portals, room labels and escape/reset behavior.
- Provide both free exploration and a clear guided route when appropriate.
- Use semantic HTML overlays for controls, labels, menus and accessible descriptions.
- Provide a non-3D equivalent for essential content and actions; support keyboard operation and reduced motion.
- Mobile controls must be designed explicitly, not squeezed from desktop controls.

## Asset pipeline
- Prefer GLB for single-file runtime delivery unless a reason requires glTF + external resources.
- Inspect geometry, transforms, pivots, normals, UVs, material slots, texture dimensions, animation clips and licensing before integration.
- Use compression/instancing/LOD/texture atlases where appropriate; measure visual quality after optimization.
- Record asset source, creator, license, attribution requirements and modifications.
- Do not use unlicensed assets or claim generated placeholders are production assets.

## Runtime and performance
- Lazy-load the 3D scene and heavy assets; keep meaningful HTML content visible before the scene is ready.
- Add loading progress, failure UI, retry and low-capability fallback.
- Bound device pixel ratio, shadow quality, post-processing, draw calls, texture memory and geometry complexity.
- Avoid allocations and React state updates in per-frame loops; reuse objects and use demand rendering when appropriate.
- Explicitly dispose geometries, materials, textures, render targets and renderer resources when their lifecycle ends.
- Test context loss/recovery, resize, orientation changes, tab backgrounding and low-end mobile behavior.
- Record FPS/frame-time, scene memory indicators, initial asset transfer size and time-to-interactive on representative hardware.

## Verification
- Test navigation bounds, collision, camera clipping, clickable objects, focus, keyboard, touch and reduced motion.
- Capture screenshots/video for representative states and viewport sizes.
- Verify asset loading and fallback with network throttling and failed requests.
- A visually impressive scene that traps the user, blocks content or crashes mobile is a failure.
