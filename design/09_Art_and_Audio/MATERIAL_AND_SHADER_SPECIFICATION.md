# Material and Shader Specification

**Status** — Production guidance. Tinbell has rendered in the Editor. Windows presets, full-load Player performance and artistic acceptance remain open.

## Scope and project configuration

This specification adopts the approved visual target for this work: an angular Gothic river harbor built from dark slate, stone, timber, and restrained bronze, with cyan/teal spirit light, warm amber practical lanterns, and airy mist. Keep the scene atmospheric and welcoming rather than horror-led. Preserve the fixed elevated three-quarter orthographic camera and clear view of the playable floor, gates, passengers, routes, access, and state overlays.

The [Art Direction Bible](ART_DIRECTION_BIBLE.md) is the authority for creative style and presentation. This specification owns the material, shader, rendering, and profiling baseline; it does not approve any generated asset or claim runtime validation.

The live project files report **Unity 6000.6.12f1**, direct dependency **Universal RP 17.6.0**, and resolved **Shader Graph 17.6.0**. `GraphicsSettings.asset` has a null default pipeline, while `QualitySettings.asset` selects quality index 1 (`PC`) with `PC_RPAsset` and assigns `Mobile_RPAsset` to the `Mobile` level; the Standalone default is index 1. Both GUIDs resolve to URP assets and renderer data in `Assets/Settings`. URP is therefore assigned in the serialized quality settings for PC and Standalone. Unity's [active-pipeline configuration guide for 6000.6](https://docs.unity.com/en-us/engine/6000.6/manual/render-pipelines/universal-render-pipeline/introduction/installing-and-configuring-urp/upgrading-from-birp/install-urpinto-aproject) documents quality-level assets as overrides to the Graphics default. This does not prove that the declared Editor opens the project cleanly, packages import and compile, shaders render, a Player builds, or any scene meets visual/performance acceptance. Verify those in the declared Editor and a Player before treating the baseline as runtime validated.

## Selected baseline

Use the smallest shared material set that supports the approved art direction and the management camera. The baseline uses clear silhouettes, smooth modeled curves and bevels, broad color blocks, shared atlases, and restrained material response to carry the style; avoid relying on expensive surface effects to make the scene readable.

| Surface or effect | Selected baseline | Alternatives considered and why they are not the baseline |
|---|---|---|
| Architecture, docks, floors, fixtures, and vessels | Shared URP Lit material family with low-to-moderate smoothness, restrained metallic response on bronze only, atlas-driven color/detail, and vertex or mesh color where useful. Use one primary Lit shader and a small set of property-driven materials. Model silhouette changes and light-catching edges in geometry. | A fully custom toon shader or per-asset shader would add variant and validation work before the renderer is active. Flat Unlit materials would make the angular forms harder to read under the intended harbor lighting. Reconsider a shared stylized Lit Shader Graph only if the standard Lit baseline cannot hold the palette in a verified render. |
| UI markers, route/access overlays, and state graphics | Shared Unlit material family. Keep shapes, patterns, and labels clear over the floor and never communicate a state by hue alone. | Lit overlays can lose contrast as world lighting changes; unique per-state shaders add no useful information. |
| River water | Keep the opaque HarborWater shader with layered currents, reflected light shapes and localized wakes. | Keep an authored waterline and a simpler ripple path available when screen inputs and extra effects are off. |
| Spirits | Mostly opaque shared Lit material, with cyan/teal emission confined to an authored mask or small surface regions. Use a simple emissive rim only if it reads in the target camera without reducing silhouette or path contrast. | Whole-body alpha transparency creates sorting and overdraw costs and can make party counts and service states unclear. Additive full-body glow is visually harsh and obscures neighboring objects. |
| Mist and distance | Use distant low-contrast geometry or one limited background haze layer beyond the playable cells. Keep the floor, river edge, gates, and access route free from haze. | Volumetric fog and multiple screen-filling transparent layers are not justified by the fixed camera and introduce GPU cost and broad overdraw. Keep the aerial perspective authored and subtle. |
| Lanterns and spirit accents | Emissive geometry/materials carry the visible source. Bake any useful static illumination into the environment; begin with no runtime shadow-casting local lights. | A point light and real-time shadow for every fixture multiply light/shadow work without improving gameplay feedback. Add a small number of unshadowed runtime lights only if a measured visual test shows the baked/emissive treatment is insufficient. |
| Small event VFX | Begin with pooled, low-count Particle System effects using shared Unlit/particle materials for short wakes, sparks, or confirmations. Keep each event localized and freeze or use a static equivalent under reduced-motion settings. | VFX Graph and compute-backed effects are not justified for the bounded, low-count presentation. Adopt them only after a repeatable scene profile shows a particle-scale need and verifies platform support. |

Use shared URP materials for common surfaces. Keep purpose-built shaders for the river, spirit surfaces and other distinct responses where the camera demonstrates the need. Check the actual pass count and Player variants.

## Palette, texture, and UV conventions

- Use dark slate, stone, and timber as separate readable value groups. Bronze is a restrained accent, not a mirror-like surface. Cyan/teal identifies spirit light; amber identifies practical lantern light and authored urgency. Maintain floor and route contrast at default zoom, including grayscale checks.
- Favor broad painted or atlas-authored value changes and angular silhouettes over high-frequency noise, layered normal detail, or large smoothness differences. Material response must not make an otherwise legible floor or fixture visually busy.
- Retain the existing asset requirements: **1 world unit = 1 m**, proposed **1.5 m cells**, UV0 for surface textures, a separate lightmap UV channel for static structures, a **2K shared terminal atlas**, **1K shared prop textures**, and no required unique 4K textures. Keep source textures distinct from runtime exports and pad atlas islands to prevent edge bleed.
- Keep common surfaces on a small number of atlases and shader families. Use texture/material properties for authored palette variants while keeping the same shader variant; avoid shader keywords for simple color swaps. Do not split an atlas solely to create cosmetic variants unless it improves readability or a measured streaming/build concern.
- Preserve the existing provisional limit of **12 visible material instances per terminal, excluding UI**. Count materials in the target camera and record the measurement; it is a ceiling to validate, not an achieved count.
- Use opaque rendering by default. Reserve alpha blending for genuinely see-through windows or small effect accents, water only if the verified visual test requires it, and localized route/event overlays. Keep transparent pixel coverage and overlapping layers low; avoid stacked transparent surfaces over passengers, grid cells, or operational UI. Alpha-clipped geometry is a separate choice for hard cutouts such as a leaf/sign silhouette, not soft mist.
- Keep UV scale consistent across modular pieces and avoid visible seams at cell/module joins. Lightmap UVs must be non-overlapping and checked after import; preserve material/texture links and validate normal/tangent response in the target project.

## Lighting, shadows, and post-processing

- Treat this as a static architectural set with a moving presentation layer. Start from baked lighting for static halls, dock structures, and fixed lantern contribution, plus a restrained main directional fill that keeps passengers and fixtures readable. Dynamic passengers and ferry presentation receive simple shared lighting; do not make real-time shadow casting part of every character or prop.
- Begin with no additional runtime shadow-casting lights. Use emissive lantern surfaces and their baked contribution for practical lighting. If silhouettes need another light, test a small number of unshadowed accents against a matched baked baseline and retain them only if the Player profile and visual comparison justify the cost.
- Keep shadows short, soft enough to fit the illustrated forms, and outside critical route contrast. The first target has no real-time local-light shadow maps. Enable a main-light real-time shadow only if a measured camera test demonstrates a material clarity gain and both target tiers remain within the frame-time budgets below.
- Use URP post-processing only after pipeline activation. A low-intensity Bloom test may help amber and cyan emissive accents; it must stay localized, preserve marker/label contrast, and have a quality setting that can be disabled. Do not use depth of field, motion blur, heavy vignette, chromatic aberration, screen shake, or full-screen glow. No post effect may cover the playable cells or carry information that is absent from the UI.
- No additional renderer feature is required for baseline readability. Compare the existing PC ambient occlusion feature against authored contact shading with the feature disabled. Require visual evidence and a Player profile before adding another pass.

## Graphics settings and fallback art

The player should be able to pick out the lit entrance, count waiting spirits and follow the boarding route on the least expensive settings. Build that view first. Spend extra GPU time on softer light, better surface response and finer motion. A missing effect must never make the ferry look stranded, a gate look closed or a passenger disappear.

### What the project has today

The 21 December playable World review supersedes the older Tinbell occlusion settings below. PC uses HarborOcclusion through a URP Full Screen Pass before transparents. Keep the existing feature name for review toggles. The camera has a negative near plane, so measure relative surface depth and fade tiny contacts at map scale. Preserve authored shading with the pass disabled. See World contact shadows in the game production ledger and outputs/qa/world-ao/horizon. The 0.74 ms median difference on one RTX 5070 includes synchronization. Recheck on target hardware before setting quality tiers.

The 17 December 2026 inspection used the Tinbell scene at Unity project commit `c95de5e`. These are saved settings. Confirm the effective pipeline, camera, passes and overrides in a running Player before drawing performance conclusions.

- Standalone selects `PC`. The PC asset selects Forward+, render scale 1.0, HDR and one sample per pixel (MSAA off). It requests depth and opaque textures. The PC renderer includes active full-resolution screen-space ambient occlusion (SSAO). The Tinbell camera uses SMAA with post-processing enabled. `VP_TinbellEvening` includes Neutral tonemapping, color adjustments and bloom. These effects have separate controls.
- `Mobile` selects Forward, scale 0.8 and no pipeline request for depth or opaque textures. It has no SSAO feature. It is a useful stress case. It does not define the future Windows Low preset.
- `HarborWater.shader` is an opaque custom shader. Its sky, broken lantern reflections, shrine light and quay shading are authored in the shader. Keep this working path. The current light pools and contact meshes are also useful when screen-space effects are off. Do not assume a lighting bake or a reflection probe exists because the pipeline supports one.

### What to build into each asset

| Area | Keep on every setting | Add only where visible and affordable | What to check with it off |
|---|---|---|---|
| Hall, gates and quay | Model the bell opening, roof thickness, arch returns and projecting stone in Blender. Use deliberate bevels, smooth or weighted normals on suitable hard surfaces, trim sheets and broad value changes. | Bake curvature, occlusion and normals for mortar and carving. Vary damp stone with vertex masks and sparse decal marks. Fade small detail in lower mips. | Roof edges stay continuous, posts meet the floor and trim stays clear of route markings. No painted shadow where an upgrade removes a wall. |
| Ferry | Keep hull sheer, gunwale thickness, gangway, cabin openings and the dark waterline in the base shape. Separate varnished wood, cloth and bronze by color and roughness. | Normal maps for grain, restrained edge wear, glints from a baked reflection probe, localized wake and caustics near the landing. | Check the hull against bright water during approach and departure. No reflection or shadow of the departed boat remains attached to the dock. |
| Spirits | Give each destination a different body and motion. Preserve the eyes, readable contour and gap above a soft contact shadow. Use opaque gradients and a restrained viewing-angle rim for the pearl or mineral surface. | Add a soft light ramp, local highlights, trailing flecks or a short dissolve that follows a real arrival or departure. | Count overlapping spirits from the elevated camera. Disabling bloom, particles or rim accents must preserve gaze, party grouping, selection and the moment of boarding. |
| River | Keep the teal depth gradient, dark quay edge, warm reflection shapes and ferry wake cue. Use a static current pattern for reduced motion. | Scale ripple layers, reflection breakup and caustic motion. Use shoreline masks or depth intersections only when their inputs exist. | Check water against the shore with scene color and depth sampling unavailable. Use an authored shoreline strip instead of a missing foam or depth sample. |
| Lighting | Paint clear light and shadow groups. Keep luminous panes and lantern cores visible without bloom. Use soft local contact shapes and restrained baked occlusion, including under the benches. | Test baked indirect light on immutable buildings, light probes on the moving vessel and queue, soft main shadows, window cookies and downsampled SSAO. | Avoid doubled black corners with AO enabled. With shadows off, the cabin still sits on the hull. Sample the full boat path for probe lighting jumps. |
| Distance and life | Push the far bank back with quieter colors, lower contrast and fewer shapes. Use stable distant silhouettes. | Test height-based haze beyond the play area, wind on foliage tips and small pools of leaves or embers. Use simplified distant meshes or impostors only if zoom transitions hold up. | No hard horizon, billboard pop, moving roots or frozen particle clutter. Keep the route clear and retain event cues when ambient motion stops. |

Bake lighting only where the receiver and its occluders stay put across upgrades. Check a second non-overlapping UV set, lightmap seams, probe coverage and memory. Keep moving passengers, boats and replaceable stalls out of permanent shadows. A custom shader must actually sample the relevant probe, lightmap or shadow data before counting it as supported. Keep an authored ambient fill for surfaces without those inputs.

### Proposed Windows settings

These are starting points for comparison. Low, Balanced, High and Custom are proposed player choices. No menu, runtime switch or measured hardware result is implied.

| Control | Low | Balanced | High |
|---|---|---|---|
| Resolution and edge smoothing | Start at native output with FXAA, test a lower internal scale if GPU-bound | Native scale and SMAA | Native scale and high-quality SMAA, compare optional TAA in motion |
| Textures and geometry | Coarser nonessential mips, simplified distant scenery | Standard mips and normal detail | Higher detail on close surfaces where memory allows |
| Shadows and ambient occlusion | Authored contacts and baked shading, dynamic shadows and SSAO off | Test a short main shadow range and downsampled SSAO | Increase main shadow resolution and AO quality only where the camera reveals a gain |
| Water and reflections | Authored color, reflection bands and simple wake | Layered current and baked surroundings | Finer ripples and localized caustics, retain the same shore and hull masks |
| Atmosphere and particles | Background color separation, minimal event effects | Light haze and limited ambient motion | More localized particles and wind variation without increasing board clutter |
| Post-processing | Bloom off, base color and exposure intact | Subtle glow and restrained grading | Same palette and exposure, smoother highlights where justified |

Keep screen resolution, internal render scale and UI scale separate. Render HUD, labels and icons at output resolution. Texture quality must keep UI, route patterns and eye masks legible. Check the lowest supported scale at both zoom limits. If the scene is CPU-bound, investigate lights, submission, update counts and animation before lowering resolution.

Offer individual overrides for AA, textures, shadows, SSAO, water detail, reflections, atmosphere, particles and bloom. A changed value selects Custom. Restore defaults and allow reverting display changes. Save requested values separately from the supported combination, explain unavailable options and keep a safe launch fallback. Preset changes must preserve reduced motion, accessibility options and gameplay timing. Recheck changes after restart and while zooming, boarding and switching UI panels.

### Dependencies and exclusions

- Treat bloom, grading and tonemapping separately. For a full post-off path, tune a directly displayable palette and exposure so white lantern centers and colored ghost eyes retain detail. Check that camera AA actually runs when post-processing is disabled. Compare with AA off as well.
- Check every consumer before removing a depth prepass, depth texture, opaque copy or motion vectors. SSAO and depth fades can request inputs independently. Verify the removed passes in Frame Debugger. Disable unused layers and passes rather than setting their strength to zero.
- Compare TAA against SMAA on the moving ferry rail, spirit eyes, wake and thin roof edges. In this URP version do not pair TAA with MSAA, camera stacking or dynamic resolution. Fall back to a compatible mode if history trails or required inputs fail.
- Defer ray tracing, real-time planar and screen-space reflections, screen refraction, full subsurface scattering, parallax occlusion, volumetric shafts, contact ray marching and PCSS until a specific visible shortcoming survives cheaper options. A feature on a wish list does not establish URP support. Keep depth of field, tilt-shift blur, motion blur, flares and local exposure shifts out of normal play.
- Keep shader variants bounded. Reuse shared material families, preserve channel conventions and test a built Player for stripped variants. Changes to static lighting, renderer assets or settings persistence need coordination with the partner.

### Visual and performance sign-off

1. Save a reproducible view with the HUD, a waiting group, guide, open gate, landing lamps and ferry. Match camera, zoom, upgrade state, lighting, animation time and crowd. Capture normal play, wide and close views and a moving departure. Compare the same state on Low, Balanced and High.
2. Switch each changed effect off in isolation, then disable all optional effects together. Include shadows plus SSAO off, post plus AA off, water without screen inputs, and reduced motion without particles. Repeat with the relevant effects enabled together. Reject clipping, shimmer, doubled shadows, transparent sorting errors, lost faces, unreadable prompts and any change in apparent route or occupancy.
3. Check native-size crops, grayscale and playback at normal speed. Confirm that the player can identify the open gate, follow its route, distinguish the ferry from the quay and count the waiting group in every capture. Correct the base art first if an effect is hiding a defect.
4. Use the full workload and hardware targets below. Log the commit, actual GPU and driver, API, effective settings, warmup and sample window, CPU/GPU p95 and p99, memory, draws and extra passes. Compare matched runs with one change at a time. Include a lower-end or integrated GPU where available and record untested hardware explicitly. Keep screenshots, motion footage, profiler evidence and unresolved defects together. A fast Editor capture cannot establish a hardware tier.

### Unity 6000.6 references

Use Unity's [URP performance guide](https://docs.unity.com/en-us/engine/6000.6/manual/render-pipelines/universal-render-pipeline/introduction/configure-for-better-performance) for pass costs and buffer dependencies, [SSAO settings](https://docs.unity.com/en-us/engine/6000.6/manual/lighting-overview/lighting/shadows-in-urp/post-processing-ssao/ssao-renderer-feature-reference) for downsampling and normal inputs, and [anti-aliasing guide](https://docs.unity.com/en-us/engine/6000.6/manual/render-pipelines/universal-render-pipeline/anti-aliasing) for temporal restrictions. Check [light probes](https://docs.unity.com/en-us/engine/6000.6/manual/lighting-overview/direct-and-indirect-lighting/light-probes/light-probes) for moving subjects and [reflection probe types](https://docs.unity.com/en-us/engine/6000.6/manual/lighting-overview/reflections/ref-probe-types) for environment captures. Verify behavior against the installed package and the active camera.

## Shared shader, atlas, and batching policy

- Keep the number of shader assets and keyword combinations low. Share the Lit and Unlit shader variants across environment, fixtures, characters, overlays, water, and simple particles where their rendering roles match. Keep graph properties explicit and use separate graphs only for distinct surface behavior.
- Prefer Unity's SRP Batcher for CPU render setup after URP is active and the shader is compatible. It reduces render-state setup cost; it does not merge draw calls. Use common meshes/materials and static batching for suitable fixed architecture only after checking added mesh memory and culling behavior. Compare GPU instancing for repeated identical meshes only when profiling shows it improves the measured scene. Do not enable a more complex batching mode based on the name of the technique alone.
- Preserve reuse and atlas assumptions in [Asset Requirements](../10_Asset_Requirements/ASSET_REQUIREMENTS.md) and its [Asset Manifest](../10_Asset_Requirements/ASSET_MANIFEST.csv). Environment modules, passengers, and props must use their specified shared atlas/texture families. Keep UI material/draw behavior separately measured because the existing material ceiling excludes UI.
- Use the Frame Debugger to confirm actual draw events, shader variants, shadow passes, and transparency order. When URP is confirmed active, its Rendering Debugger can help expose overdraw/lighting complexity; neither tool proves Player performance by itself.
- Keep current LOD direction: roof/shell LODs only where the actual view distance benefits, and the vessel's authored 20 m / 40 m LOD transitions. For the fixed orthographic view, verify that each transition is visible and useful; do not add LOD complexity to on-screen silhouettes without measured benefit.

## Provisional budgets to preserve

The values below are copied from the current technical and asset specifications. They are **provisional targets, not measured results, validated hardware requirements, or store promises**. Do not lower or relabel them as achieved in this material specification.

| Target | Current provisional value | Acceptance context |
|---|---:|---|
| Visible triangles | **<450,000** | Full active terminal at the maximum authored passenger count plus optional ambient attendants; count the target orthographic camera's visible geometry. |
| Visible draw calls | **≤250 before shadow passes** | Full active terminal and target camera; report shadow passes separately. |
| Resident texture data | **≤512 MB** | One active terminal and shared assets in the loaded state; use a Player memory capture. |
| Visible material instances | **≤12 per terminal, excluding UI** | Existing Asset Requirements ceiling; count in a full terminal capture and report UI separately. |
| Active passenger/fixture animation instances | **≤100** | Full active terminal, with the maximum authored passenger count and optional ambient-attendant count. |
| Minimum performance tier | i5-8400-class CPU, GTX 1060 6 GB-class GPU, 8 GB RAM, SSD; **1920×1080 Low** | Proposed reference class; exact hardware, drivers, and graphics API remain to be selected and recorded. |
| Minimum frame target | **30 FPS; p95 ≤33.3 ms; p99 ≤50 ms** | Full terminal shift at 1× and 8×; report CPU and GPU frame time separately. |
| Recommended performance tier | Modern 6-core desktop CPU, GTX 1660-class GPU or equivalent, 16 GB RAM, SSD; **1920×1080 Balanced** | Proposed reference class; exact hardware, drivers, and graphics API remain to be selected and recorded. |
| Recommended frame target | **60 FPS; p95 ≤16.7 ms; p99 ≤33.3 ms** | Full terminal shift at 1× and 8×; report CPU and GPU frame time separately. |

The bounded render workload remains the current performance specification: one terminal scene, a maximum authored shift of **32 parties / 48 people**, at most **four Dispatch Orders**, a **12×8 (96-cell)** layout and the maximum legal fixture combination. Do not profile only an empty art scene or a single decorative prop and treat that as full-game rendering acceptance.

## Acceptance and profiling gates

1. **Pipeline gate:** inspect the PC and Mobile URP assets assigned to their Quality levels and the Standalone default; verify render-pipeline selection, Renderer, settings, and shader import/compile in Unity 6000.6.12f1. Confirm the declared URP 17.6.0 / Shader Graph 17.6.0 project pairing opens and builds cleanly. Serialized assignments are not a pass for URP-specific acceptance.
2. **Visual gate:** import a representative modular hall, dock/water edge, one lantern, one spirit, one passenger group, and route/access overlays. Inspect at default orthographic zoom and minimum zoom. Check silhouette, Gothic angularity, dark-surface value separation, bronze response, cyan/teal edge readability, amber glow, mist limits, grid/route/access contrast, transparency sorting, grayscale, and reduced-motion behavior. This is a review fixture list, not authorization to create assets in this task.
3. **Material/shader gate:** inspect atlas edges, UV seams, lightmap UVs, normal response, all material links, shader variant count, and shader compile warnings. Verify that color variants do not introduce unnecessary shader variants and that transparent layers do not wash out the board.
4. **Scene gate:** measure the full active terminal using the maximum legal fixture combination and authored population; include shadow passes, UI, water/wakes, ambient lights, and VFX in the capture. Record triangles, draw calls, materials, texture memory, active animation instances, transparent overdraw, batch breakdown, visible ranges, and quality settings.
5. **Player profiling gate:** use release-like Development Player captures on an exact named minimum-class and recommended-class Windows machine at their respective 1920×1080 presets. Warm up, profile a stable sample during a complete maximum-load shift at 1× and 8×, and report p95/p99 CPU and GPU timing separately. Use Unity Profiler/Frame Timing Manager for timings; Rendering Profiler/Frame Debugger for counts and event order; Memory Profiler plus process memory for loaded textures/meshes/materials. If a target tool or API cannot measure a field on that build, state the gap rather than substitute Editor timings.
6. **Decision gate:** keep this baseline only if both target tiers meet their current provisional budgets and the art/legibility review passes. If a budget fails, identify the measured hot pass or asset class, test one bounded change against the same capture setup, and retain the visual acceptance checks. No target is considered passed based on package declarations, Editor appearance, static analysis, upstream documentation, or successful import alone.

The existing [full-game Performance Specification](../11_Technical_Architecture/PERFORMANCE_SPECIFICATION.md) remains the owner of the provisional frame, memory, simulation, and stress-workload targets. This document adds no claim that any target has been achieved.

## Official documentation

Unity's online manuals may redirect a versioned package URL to its engine manual. Use the pages below for feature behavior; the project package lock remains the source of the project's declared package versions.

- [URP introduction, Unity 6000.6 / URP 17.6 documentation route](https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@17.6/manual/index.html)
- [Shader Graph 17.6.0 manual](https://docs.unity3d.com/Packages/com.unity.shadergraph@17.6/manual/index.html)
- [URP Lit, Unlit, and Shader Graph material reference, Unity 6000.6](https://docs.unity.com/en-us/engine/6000.6/manual/materials-and-shaders/built-in/shaders-in-universalrp/prebuilt-shader-graphs-urp)
- [URP lighting and shadow optimization, Unity 6000.6](https://docs.unity.com/en-us/engine/6000.6/manual/lighting-overview/lighting/shadows-in-urp)
- [URP performance configuration, Unity 6000.6](https://docs.unity.com/en-us/engine/6000.6/manual/render-pipelines/universal-render-pipeline/introduction/configure-for-better-performance)
- [SRP Batcher behavior and compatibility, Unity 6000.6](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/graphics-performance-profiling/in-urp/reduce-draw-calls-urp/srpbatcher/srpbatcher)
- [Static batching and memory considerations, Unity 6000.6](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/graphics-performance-profiling/reduce-draw-calls/draw-call-batching/static-batching-enable)
- [Bloom Volume Override, Unity 6000.6](https://docs.unity3d.com/6000.6/Documentation/Manual/urp/post-processing-bloom.html)
- [Unity profiling tools reference, Unity 6000.6](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/performance-profiling-tools)
- [Frame Debugger, Unity 6000.6](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/graphics-performance-profiling/profile-rendering/frame-debugger)
