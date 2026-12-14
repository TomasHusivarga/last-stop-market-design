# Performance Specification — Full-Game Targets

**Status:** Provisional measurable engineering targets. The full authored content/economy bundle validates against its schemas, but no Unity runtime, target-machine profile or performance trace exists; none of these figures is a measured result or a store requirement.

## Current Unity render-pipeline configuration

The Unity project declares Editor **6000.6.12f1**, Universal RP **17.6.0**, and resolved Shader Graph **17.6.0**. `GraphicsSettings.asset` has no global pipeline fallback (`m_CustomRenderPipeline: {fileID: 0}`), but `QualitySettings.asset` assigns non-null pipeline assets to both quality levels: **Mobile** references `Mobile_RPAsset` and **PC** references `PC_RPAsset`. Mobile excludes Standalone; the serialized current-quality index is **1** (PC), and the Standalone default quality index is also **1**. Both asset GUIDs and their renderer-data references resolve in the project. This establishes configured URP assets in project files; it does not establish that the Editor opens cleanly, the active Player selects the intended tier, shaders compile, or the target scene renders correctly. Record the actual quality tier, renderer, resolution, color space and relevant render settings in every future profile.

## Bounded workload

The planned content bundle has five fixed authored terminals × six deterministic shifts, twelve authored challenges, and three bounded free-play templates. A shift has two prepared Dispatch Order intervention tokens, or four with the Dispatch Board; each token invokes Reroute or Priority Call and has no separate timer. Simulation uses a 0.25-second tick with 1×/2×/4×/8× speed; 1× is default. At 8× the runner processes 32 fixed simulation ticks per real second while preserving every tick and event. Closed-game time produces no simulation progress.

Only one terminal scene is active at a time. The campaign map and saved results are data, not live simulated objects. No procedural worlds, network replication, background production or thousands-of-entity economy are in scope. The authored workload bounds are 32 parties/48 people per shift, up to two gates with 20-person base and 28-person upgraded capacity each (subject to the 48-person shift cap), four Dispatch Orders maximum, `maximumOwnedInventoryCrates` = 24 across warehouse and terminals (warehouse capacity is separately 24), two queue rails and four covered walkway segments per terminal, and a 12×8 (96-cell) layout. Fixture instance caps are per fixture definition in `economy.json`; the stress fixture must instantiate the maximum legal combination from that catalog rather than invent a separate cap. Route work is bounded to 32 live party routes over at most 96 cells each, plus valid destinations from the active fixture/gate catalog. No active-shift persistence or offline simulation is profiled.

## Target configurations and provisional engineering budgets

These are proposed Windows PC configurations and targets, not measured results, validated requirements, or store promises. Use a reproducible minimum-profile reference of an Intel Core i5-8400-class CPU, NVIDIA GTX 1060 6 GB-class GPU, 8 GB RAM, and SSD at 1920×1080 Low settings. The actual named machine, drivers, Unity build, URP settings, and measurements must be recorded before claiming a pass. The recommended configuration targets 1920×1080 Balanced settings.

| Tier | Reference configuration | Resolution and preset | Frame target |
|---|---|---|---|
| Minimum | i5-8400-class CPU, GTX 1060 6 GB-class GPU, 8 GB RAM, SSD; exact device not yet selected | 1920×1080 Low | 30 FPS; p95 frame time ≤33.3 ms, p99 ≤50 ms |
| Recommended | Modern 6-core desktop CPU, GTX 1660-class GPU or equivalent, 16 GB RAM, SSD; exact device not yet selected | 1920×1080 Balanced | 60 FPS; p95 frame time ≤16.7 ms, p99 ≤33.3 ms |

The named minimum-class reference is for repeatable profiling selection, not evidence that the game runs at target. Do not describe the recommended class as a compatibility guarantee until tested.

| Area | Provisional target | Measurement method |
|---|---|---|
| Render frame time | Minimum: 30 FPS, p95 ≤33.3 ms and p99 ≤50 ms; recommended: 60 FPS, p95 ≤16.7 ms and p99 ≤33.3 ms during a full terminal shift at 1× and 8× | Unity Profiler/Player build at each tier's resolution and quality preset; report CPU and GPU frame time separately |
| Simulation tick | p95 ≤2.5 ms and p99 ≤8 ms for the largest authored shift on the baseline CPU | Instrument fixed tick phases; include route, queue, service, automation, order and economy-event evaluation |
| 8× catch-up | No dropped ticks; return to less than 0.5 real seconds of backlog after a 5-second forced render stall | Deterministic stress fixture and simulation tick/event hash comparison |
| Steady-state allocations | 0 managed bytes allocated by the simulation tick after warm-up; UI/render allocations reported separately | Unity Profiler allocation call stacks during a max-load shift |
| Memory | Game process working set ≤1.5 GB with one terminal loaded, full campaign profile and two rolling save backups | Repeat after traversing all terminals and returning to campaign map; record peak and retained memory |
| Save I/O | Campaign checkpoint write p95 ≤250 ms; full profile ≤8 MB before compression | Measure atomic temp-write, validation, checksum, replace and backup on baseline storage; checkpoint excludes active shift state |
| Content load | Cold terminal load ≤5 s; warm terminal switch ≤2 s | Release-like build, record 10 runs and report median/p95 |
| Route preview | p95 ≤100 ms after a legal fixture edit at the largest authored layout | Profile the synchronous player-facing preview and worst legal candidate-placement sweep |

These are intentionally bounded targets for a small authored simulation, not hardware guarantees. If profiling misses a budget, first identify the measured hot path; do not add ECS, job systems, pooling frameworks or asynchronous content loading without evidence that they solve it.

## Rendering and asset limits

Use these provisional integration ceilings for the full active terminal scene at the maximum authored passenger count plus the optional ambient-attendant count: <450,000 visible triangles, ≤250 visible draw calls before shadow passes, ≤512 MB resident texture data for the active terminal, ≤12 visible material instances per terminal excluding UI, and ≤100 simultaneously active passenger/fixture animation instances. These are provisional pass targets, not measured results or approved per-asset specifications; all remain subject to measurement on a named target PC in a release-like build with the target camera and quality settings. Verify actual camera visibility and GPU time. Count UI materials separately.

Load the active terminal and a small set of shared passenger/fixture assets. Release or unload terminal-specific assets on scene transition unless profiling demonstrates a hitch that requires a bounded cache. Keep interface assets and route overlays separate from authored gameplay state. Use URP batching and texture compression only after reviewing visual quality on the baseline machine. The selected style's detailed limits for atlases, transparency, emission and shadows are in the [Material and Shader Specification](../09_Art_and_Audio/MATERIAL_AND_SHADER_SPECIFICATION.md); profile those effects in the same full-scene capture rather than treating import or Editor appearance as performance evidence.

## Stress workload and checks

Profile the following release-like scenarios using the current authored bounds and maximum legal fixture combination from the economy catalog:

1. Shift start with all authored arrival groups released, four intervention tokens available, full legal fixture set, longest service chain and maximum queues.
2. 8× speed during simultaneous arrivals, service completions, stock sales, one valid Reroute, one valid Priority Call and a departure cutoff.
3. Repeated route previews after each legal placement candidate on the largest layout; include accessibility constraints and automation policy changes.
4. Campaign map traversal across five terminals, opening reports, restoring a save, then loading another terminal.
5. Repeated save/restore across two campaigns and all three free-play templates, measuring memory for retained scene objects and result histories.
6. Five consecutive resolved shifts without restarting the application, saving only stable between-shift checkpoints; simulate a forced close during a run and confirm restart from the pre-shift checkpoint without settlement.

Simulation performance must be independent from render-frame scheduling. A slow render frame may delay presentation but cannot skip ticks, reorder a queue, spend a token on an invalid command, or alter a boarding result. Compare final state and event hashes across 30, 60 and 120 FPS render schedules and each speed option.

## Release status and dependencies

- The reference hardware classes, target resolution/presets, and minimum/recommended frame targets are proposed above; exact physical machines, driver versions and performance-profile presets remain unselected and unmeasured. The project already contains PC and Mobile URP assets; record the actual selected tier and settings rather than treating package presence as a measured result.
- Content/economy definitions establish parties, people, gates, stock, queue rails, walkway segments, grid, free-play generation limits and per-fixture instance caps. Generate the maximum legal fixture combination from the loaded catalog before profiling. Exact baseline hardware and quality settings must be recorded for each measurement.
- All performance and asset budgets remain provisional until measured on a named target PC in a release-like build with recorded settings and a representative terminal scene reviewed in Unity.
- Performance profiling is still unrun: no build, player benchmark, draw-call count, memory peak, tick profile or sustained-session test has been performed. Update this document with measured machine/build/settings and raw profiler evidence before claiming any budget passed.
