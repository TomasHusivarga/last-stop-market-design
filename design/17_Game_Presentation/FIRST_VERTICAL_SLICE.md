# First Audiovisual Prototype: Scope and Acceptance Brief

> **Current design · D-055** — The new playable target is Tinbell plus a second purchasable harbor operating at the same time. [Real-time rules and test cases](../REALTIME_RIVER.md). Earlier shift, unlock and settlement rules below are historical.

## Previous design reference

**Status:** bounded prototype brief for the selected Spectral River Harbor visual direction; not a production commitment or full-game approval. Treat the [Art Direction Bible](../09_Art_and_Audio/ART_DIRECTION_BIBLE.md), [Color and Lighting Bible](../09_Art_and_Audio/COLOR_AND_LIGHTING_BIBLE.md), and [First Unity Reference Scene plan](../09_Art_and_Audio/FIRST_UNITY_REFERENCE_SCENE.md) as the visual target. The supplied terminal, key-art, and Charter images are AI-assisted concept art, not Unity renders, exact gameplay screenshots, or approved production assets. Create only the explicitly bounded slice assets; keep the game rules and acceptance claims below unchanged.

## Objective

Produce the first reviewable audiovisual prototype of one playable terminal operation in the selected Spectral River Harbor setting. It should show whether the approved game rules can be read through one consistent view: the player sees a bounded layout, plans a passenger route and service, starts a timed departure, watches passenger states, and receives a result that explains the outcome. The prototype establishes an asset and presentation pipeline for a later vertical slice; it does not implement the whole game. The concept images establish visual intent only and are not gameplay evidence.

Preferred content fixture is **Tinbell Pier, `TINBELL_01` (“First Whistle”)**: three authored parties, ticket service, one Gate A departure at 90 simulated seconds, and a layout/queue prediction choice. It is the smallest coherent content-defined proof. The first prototype may add `TINBELL_02` or `TINBELL_03` after the core flow is stable to show step-free routing or optional stock/concession. No automation behavior is invented for this prototype: the optional Queue Marshal provider-selection example is later at `SLATE_06_QM_PIVOT`, and Tinbell Network Operations only opens after `TINBELL_06` clears.

## Observed Unity baseline and boundaries

The Unity project is `UnityProjects/LastStopMarket`, documented as Unity **6000.6.12f1**, URP **17.6.0**, C#, Windows PC, with Input System 1.20.1, UGUI 2.6.0, Cinemachine 3.1.8, and PNG Git LFS. The only scene asset observed is `Assets/Scenes/SampleScene.unity`, containing Main Camera, Directional Light, and Global Volume. Its camera is perspective at 60 degrees, unlike the intended fixed three-quarter orthographic presentation. The Unity Assets tree contains starter/readme/tutorial content, URP settings, and input actions; no game-specific C# runtime, authored gameplay scene, game prefab, imported GameSheet model, passenger, animation, audio, or VFX was observed. GraphicsSettings has `m_CustomRenderPipeline: {fileID: 0}` despite URP assets being present; verify the active PC render asset in Editor before relying on URP behavior. This evidence does not establish that the project builds or that any render configuration is active.

This brief authorizes planning and bounded prototype work only. Keep the five-terminal, 30-operation, challenge, free-play, economy, upgrade-tree, automation, save migration, and five-cycle Charter designs as downstream scope. Do not silently shrink, replace, or claim completion of them based on the opening prototype. Do not implement campaign progression, full stock/economy, dispatch systems, save/recovery, multi-terminal automation, network simulation, or broad catalog UI merely to make this scene appear complete. Add one mechanic only when required to make the named proof honest; record that boundary.

**Implementation status:** No Unity implementation has been run for this slice. The Unity baseline below records the inspected starter project state; it does not claim that a build, import, render configuration, or runtime behavior has been verified.

## Proof mode

**Preferred: playable graybox proof.** A player can arrange/read the opening layout, start and pause the operation, observe the same authored passenger parties move through ticketing and toward Gate A, see the 90-second cutoff, and inspect a report computed from resolved simulation state. Use the fixed 0.25-second deterministic tick and stable content IDs when implementing against the design contract. Typed commands enter simulation; immutable snapshots/events feed rendering, HUD, audio and VFX. Planning forecast and final result must use the same rules. Presentation animation may interpolate movement but may never own grid position, service order, queue, cutoff or settlement. Use Spectral River Harbor as the visual target while retaining the same operation, camera framing, and acceptance criteria.

**Allowed interim proof: scripted visual demo.** A static composition or canned passenger/vessel sequence can establish composition, silhouette, material/readability direction, lighting, animation timing, and mood. Label it “scripted visual demo” or “concept”; it proves no playable layout, simulation, timing, resource, upgrade, automation, save, usability, or performance claim. Do not show fabricated forecast/result values as gameplay evidence. A direction sheet image remains a concept, not a Unity runtime capture.

## Fixed scene and presentation frame

- One 12×8 board; proposed cell size is 1.5 m and world scale 1 unit = 1 m. Treat both as design targets to confirm against the content schema before mesh authoring. Tinbell data places `dock-entry` at (5,0) and `gate-a` at (6,7). Use the selected Spectral River Harbor language: dark Gothic stone and timber, restrained cyan spectral wayfinding, and warm amber lantern light; the setting changes presentation only.
- Fixed elevated three-quarter orthographic 2.5D camera, fixed yaw/tilt, full board visible at default zoom, roofs cut away over play area, bounded zoom/pan, 16:9 review. This is the presentation target; the current sample camera does not meet it. Keep framing stable through the first-slice review.
- Minimal desktop frame: top status bar; left manifest/needs and forecast; center board; right selected-fixture/passenger inspector; bottom departure clock, pause/start controls and concise event feed. Use placeholder labels and clear, concise overlays. At minimum show entry, service, Gate A, route, passenger state, cutoff, pause/running mode, and a causal report. Do not suggest logical queue positions occupy or block navigation cells.
- Window/roof framing and occlusion must leave the entire operational footprint and feedback readable. Use shared opaque materials for structural/character geometry; keep grid/state feedback simple and favor opaque or minimally layered overlays. Use the selected Spectral River Harbor direction for the visual treatment without changing gameplay rules.

## Bounded asset checklist

These IDs come from `10_Asset_Requirements/ASSET_MANIFEST.csv`; records currently describe intended assets and planned Unity paths, not produced or imported files. Use proxies for the graybox stage and the selected Spectral River Harbor direction as the visual target. These manifest records describe intended assets and planned Unity paths, not produced or imported files.

| Package | First prototype subset | Hold for later |
|---|---|---|
| Scene/environment | One grid floor, optional shell bounds, one entry threshold, one Gate A landing, service/access-point markers and unobtrusive Spectral River Harbor treatment. Keep dimensions/pivots cell-aligned. | Complete multi-terminal kit, expansion stages, destination-specific landmarks. |
| Fixture | One `FIX_TICKET_DESK`; only if `TINBELL_03` is added: `FIX_MARKET_COUNTER` and a neutral stock indicator. Add `UI_SIGN_SERVICE`, `UI_SIGN_GATE_A`, `UI_SIGN_DEPARTURE` only as clearly legible prototypes. | Queue Marshal, Stock Runner, Dispatch Board, Gate B, warehouse rack and fixtures/policies outside the chosen wave. |
| Characters/animation | `CHAR_PASSENGER_BASE` plus only the behavior/access variants needed by the selected wave. Minimal `ANIM_PASSENGER_IDLE`, `WALK`, `QUEUE`, `SERVICE`, `BOARD`, `EXIT`; grid movement is authoritative and root motion is disabled. | Full eight-profile appearance set, attendants, full passenger variation, any motion unrelated to selected proof. Step-free route markers must follow authored data and cannot rely on outfit color. |
| Vessel | One schedule indicator is sufficient for playable cutoff proof. If a vessel is required for composition, use one distant proxy and animate arrival/mooring/departure only in the authored timetable. | Full `VESSEL_SKIF`/`COASTER`/`FERRY` fleet and final vessel art/LODs. Vessel ownership, assignment or player retiming must never be implied. |
| UI/graphics | `UI_SCREEN_SHIFT_PLANNER`, `UI_SCREEN_HALL_LAYOUT`, `UI_SCREEN_LIVE_SHIFT`, `UI_SCREEN_AFTER_ACTION` as a minimal connected subset; `UI_HUD`, service/departure/access icons, walking/waiting/service/boarding/completion/missed and step-free route markers. | Menus, campaign map, research tree, network, Charter, achievement, save-slot, full warehouse/settings screens and all unrelated icons. |
| VFX | `VFX_PLACEMENT`, `VFX_ROUTE`, `VFX_QUEUE`, `VFX_TICKET`, `VFX_BOARDING` as restrained event/route feedback; static reduced-motion versions for every implemented motion cue. | Weather, dispatch, upgrade, unlock, transfer and network effects unless that mechanic is specifically brought into scope and proven. |
| Audio | Graybox may use silence/placeholder tones; minimal service/departure/result cues may be used for timing review if available. | Final setting-specific ambience, music identity/stems, full service cue library, authored culture/character audio. No audio asset is currently observed as imported. |

## Reusable boundaries and dependencies

1. **Authored content adapter:** consumes stable IDs from `06_Progression_and_Content/content_database.json` (and, only for a chosen resource case, `05_Economy_and_Balancing/data/economy.json`). It validates the selected wave/layout/fixtures and exposes data to simulation and UI; views must not duplicate timing, capacities or prices.
2. **Simulation adapter:** deterministic fixed-tick state and typed commands; emits immutable snapshots, semantic events, and result records. It remains separate from Unity transforms, animation, audio and UI. Current project contains no observed game simulation implementation; reference models/tests in GameSheet are not proof of runtime parity.
3. **Grid/presentation adapter:** grid-to-world mapping and prefab/marker resolution; draws fixture footprints, route, step-free/access and logical queue feedback from authoritative data. It does not choose routes or change occupancy rules.
4. **Input/UI adapter:** mouse/keyboard selection and command submission; presentation reads snapshots/events and exposes pause/start plus only commands supported by the selected wave. Keep controller support outside claims until mapped and tested.
5. **Audio/VFX adapters:** subscribe to stable semantic event IDs; they add feedback and do not determine outcomes. Keep reduced-motion and mute settings in presentation.
6. **Asset mapping:** stable manifest IDs resolve prefabs, materials, clips, fonts and sounds; maintain source/runtime separation, hierarchy, pivots, footprints, provenance and import metadata. Keep prototypes replaceable and clearly labeled.

## Executable milestone sequence

| Milestone | Work and exit evidence |
|---|---|
| 0. Freeze scope and validate inputs | Verify project instructions/version/package lock, selected content IDs/layout, asset manifest rows, active URP setup and input baseline in a read-only project check. Record uncertainties. No Unity implementation has been run; no asset generation/import is claimed here. |
| 1. Graybox scene shell | Create one separate prototype scene and 12×8 floor using neutral materials; establish the fixed orthographic camera, framing, grid transform, entry and Gate A markers, board/HUD placeholders. Do not replace SampleScene or change gameplay. Exit: board and required UI fit at 1280×720 and 1920×1080; camera settings documented and repeatable. |
| 2. One playable operation | Wire only `TINBELL_01`, one ticket desk, three authored parties, pause/start/speed as already supported by selected contract, Gate A cutoff, and a result view. Connect simulation through typed commands and immutable snapshots; use deterministic fixture/replay evidence. If there is no runtime simulation to reuse, scope the implementation as a minimal temporary, isolated demonstration module, not completion of the full simulation architecture. Exit: identical input/content produces identical state/result; report matches resolved state; no fabricated outcomes. |
| 3. Clarity and selected audiovisual pass | Use Spectral River Harbor as the selected visual target. Author only the bounded environment/fixture/passenger set in the checklist and connect the minimal animation, route/status VFX, and ambience/cues. Exit: reviewed images and Unity capture show legible state, consistent silhouettes and no route/access occlusion. |
| 4. Asset import and performance gate | Import only approved source assets and inspect hierarchy/pivots/materials/UVs/scale/collision in the actual target project. Profile representative selected-slice peak passenger/effects workload in a Windows player-like build; record device, resolution, quality, CPU/GPU time, memory, render counts and overdraw before revising budgets. Exit: evidence and open defects attached; provisional targets remain explicitly provisional until measured and accepted. |
| 5. Review and stop/go decision | Review playable evidence separately from art-only evidence. Record usability observations only if an actual participant protocol is authorized and run. Identify prototype limitations, integration seams, measured task throughput, asset rework, and updated estimate. Stop after the first slice; full-game production requires a separate explicit decision. |

The milestones are gates, not permission to spend paid generation credits or install new tools. Follow root storage, image-generation, CPU/GPU idle, Unity license and asset-acceptance rules if later production work is separately authorized.

## Objective acceptance and QA evidence

**Playable evidence, if that mode is built:**

- Run the authored `TINBELL_01` fixture from its stable content ID; record build/commit, content hash, Unity version, input command sequence and deterministic state/result hash. Same data and commands produce the same result.
- A player can read the single ticket route and Gate A departure, see the three authored parties' walking/waiting/service/boarding/missed states, start and pause the run, and compare the forecast with an after-action report derived from the resolved simulation snapshot. The 90-second simulated cutoff remains authoritative.
- Board, service, entry, route and cutoff stay readable at default zoom and 1280×720; repeat layout/UI review at 1920×1080. State uses icon/shape/text as well as color. No queue marker indicates physical crowd occupancy/blocking.
- If `TINBELL_02` is included, the step-free route stays continuous and visible after each allowed layout action. If `TINBELL_03` is included, snack is optional and its stock/sales record is distinct from boarding; prove the legal no-concession path from the authored rule. Do not imply upgrade or automation behavior absent actual authored/runtime support.

**Art-only evidence:** provide labeled concept/scripted capture, fixed camera/setup description, frames of all intended passenger animation states, UI overlay readability, and audio/VFX timing where implemented. State that it validates appearance/timing only. No gameplay, player-comprehension, result, economy or performance claim follows from it.

**Technical evidence:**

- Import review: scale/orientation/pivots, topology/normals, UV0 and lightmap UV where needed, material links, collider bounds, prefab hierarchy, footprint/access metadata and grid alignment. Compare source and Unity import. Report missing references and tracking status.
- Animation review: shared rig compatibility, grid-step foot placement, pause/resume state transitions, no root-motion drift, and no animation changing authoritative position or queue/service state.
- Rendering: capture a player-like Windows build after confirming active URP. Record target device/GPU, resolution, quality settings, frame-time percentiles, CPU/GPU frame time, visible triangles/vertices, batches/SetPass, memory, UI rebuild cost, shader/transparent contribution and overdraw at maximum selected-slice passenger/effect counts. Include a Frame Debugger/Profiler capture and same-scene overdraw comparison if supported.
- **Provisional only:** the asset manifest proposes `<450,000` visible triangles for a busiest full scene, `≤12` visible material instances excluding UI, 1.5 m cells, common fixture 500–3,000 triangles, passenger 1,500–3,500 triangles and shared 1K character atlas. These are design starting points, not acceptance passes or release limits. The selected-slice measured workload and named hardware do not yet exist; set no frame-rate target or platform guarantee until they do.
- Record tests/checks actually executed and failures; schema/model checks are not Unity runtime checks. No current Unity build, import, rendering, performance or player comprehension pass is claimed by this brief.

## Blockers and resource estimate

**Blockers:** Unity project is currently only a starter/sample scene with no game runtime or imported game art; active URP assignment is unresolved in serialized GraphicsSettings and needs Editor verification; no Unity implementation has been run; design docs report no playable build or player study and production is not approved; manifest paths/budgets are plans, not proof; target PC and performance budget are unnamed. The selected setting does not approve full production or its assets.

**Low-confidence planning estimate:** about **2–4 experienced-person weeks** for the neutral one-location graybox plus minimal connected playable operation, assuming compatible authored contracts/reference code can be reused; about **4–8 additional person-weeks** for the selected, polished audiovisual treatment, import and measured iteration. A resource/upgrade/automation seam could add roughly **1–2 person-weeks** only if a real authored case is selected and supported. This is a planning judgment, not a schedule, budget, or production commitment; it excludes art-direction exploration, broad game systems, participant recruitment, paid services and rework. Replace it with actual throughput and defect/rework data after milestone 5.

## What the first prototype cannot prove

It cannot establish that the full five-terminal game is complete or fun; validate mid/late game, Network Operations, five-cycle Charter, economy balance, upgrade payback, persistent automation, save migration/recovery, accessibility across the full interface, campaign duration, replay value, commercial demand, production schedule, platform support, release readiness, or performance on unnamed target hardware. It cannot convert GameSheet model/test results into runtime parity, or concept art into approved assets. Those claims require their own representative implementation and evidence gates.

## Source of truth and linked evidence

- [Master Game Design](../MASTER_GAME_DESIGN.md) and [Project Status](../PROJECT_STATUS.md)
- [Art Direction Bible](../09_Art_and_Audio/ART_DIRECTION_BIBLE.md)
- [Color and Lighting Bible](../09_Art_and_Audio/COLOR_AND_LIGHTING_BIBLE.md)
- [Visual progression specification](../09_Art_and_Audio/VISUAL_PROGRESSION_SPECIFICATION.md)
- [Character Design Guide](../09_Art_and_Audio/CHARACTER_DESIGN_GUIDE.md)
- [Spectral Vessel Design](../09_Art_and_Audio/SPECTRAL_VESSEL_DESIGN.md)
- [Material and Shader Specification](../09_Art_and_Audio/MATERIAL_AND_SHADER_SPECIFICATION.md)
- [Game Feel Specification](../09_Art_and_Audio/GAME_FEEL_SPECIFICATION.md)
- [Visual Reference Index](../09_Art_and_Audio/Visual_References/VISUAL_REFERENCE_INDEX.md)
- [Audio Design](../09_Art_and_Audio/AUDIO_DESIGN.md)
- [First Unity Reference Scene plan](../09_Art_and_Audio/FIRST_UNITY_REFERENCE_SCENE.md)
- [Gameplay content database](../06_Progression_and_Content/content_database.json) (`TINBELL_01`–`TINBELL_06`, `layout-tinbell-12x8`)
- [Asset Requirements](../10_Asset_Requirements/ASSET_REQUIREMENTS.md) and [Asset Manifest](../10_Asset_Requirements/ASSET_MANIFEST.csv)
- [Production Roadmap](../13_Production_Planning/PRODUCTION_ROADMAP.md)
- [Incremental Redesign Contract](../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md)
- [UI/UX Design](../08_UI_UX/UI_UX_DESIGN.md)
- [Asset acceptance workflow](https://github.com/TomasHusivarga/last-stop-market-design/blob/main/design/PUBLIC_RESEARCH_REFERENCES.md) and [Unity project guide](https://github.com/TomasHusivarga/last-stop-market-design/blob/main/design/PUBLIC_RESEARCH_REFERENCES.md)
- Unity baseline: [project README](https://github.com/TomasHusivarga/last-stop-market-design/blob/main/design/PUBLIC_RESEARCH_REFERENCES.md), `ProjectSettings/ProjectVersion.txt`, `Packages/manifest.json`, `Assets/Scenes/SampleScene.unity`, `ProjectSettings/GraphicsSettings.asset`
