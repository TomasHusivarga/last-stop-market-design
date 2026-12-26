# Asset Requirements — Spectral River Harbor

**Status:** Production-facing audiovisual requirements for the approved Spectral River Harbor direction. No production assets, imports, or runtime budgets have been validated. Geometry and performance numbers remain provisional until runtime profiling.

Design dependencies: [Art Direction Bible](../09_Art_and_Audio/ART_DIRECTION_BIBLE.md), [Audio Design](../09_Art_and_Audio/AUDIO_DESIGN.md), and [UI/UX Design](../08_UI_UX/UI_UX_DESIGN.md).

Detailed authority: [Architectural Kit Specification](../09_Art_and_Audio/ARCHITECTURAL_KIT_SPECIFICATION.md), [Material and Shader Specification](../09_Art_and_Audio/MATERIAL_AND_SHADER_SPECIFICATION.md), [Color and Lighting Bible](../09_Art_and_Audio/COLOR_AND_LIGHTING_BIBLE.md), [Character Design Guide](../09_Art_and_Audio/CHARACTER_DESIGN_GUIDE.md), [Spectral Vessel Design](../09_Art_and_Audio/SPECTRAL_VESSEL_DESIGN.md), [First Unity Reference Scene](../09_Art_and_Audio/FIRST_UNITY_REFERENCE_SCENE.md), [Animation and VFX Manifest](../09_Art_and_Audio/ANIMATION_AND_VFX_MANIFEST.csv), [Thematic System Mapping](../09_Art_and_Audio/THEMATIC_SYSTEM_MAPPING.csv), and [Performance Specification](../11_Technical_Architecture/PERFORMANCE_SPECIFICATION.md). These detailed files own their named data; this document defines shared integration and acceptance contracts.

The per-asset production targets are listed in the [Asset Manifest](ASSET_MANIFEST.csv). This document owns shared conventions and acceptance rules; the manifest owns individual asset records.

## Production assumptions

- Single-player Windows PC / Steam, Unity 6000.6.12f1 and URP as stated in the current project instructions; verify the actual target project before production.
- One terminal scene is active at a time. Network views use a separate lightweight map.
- Use a shared modular 3D kit for five authored terminal stages. Do not generate each terminal as an unrelated image or model set.
- The game uses an elevated three-quarter orthographic camera, cell-based fixture placement, deterministic live shifts, fixture/policy automation, timetable-driven ferries, dispatch orders, upgrades, and a campaign network.
- Proposed cell size: 1.5 m × 1.5 m. The final dimensions and occupancy must be owned by the content schema.
- No idle/offline simulation is in scope. All generated media stays under the GameSheet outputs tree and is excluded from Git.

## Spectral River Harbor integration contract

- Art direction is supernatural river crossings in the afterlife, presented as calm, welcoming transport. Use angular stylized low-poly Gothic maritime architecture: pointed arches, clustered piers, buttresses, stone quays, weathered timber, restrained bronze, spectral cyan/teal spirits and signals, and selective warm amber practical lights. No horror treatment.
- Preserve the fixed elevated three-quarter orthographic terminal camera and separate lightweight network map. Operational floor, entrance, fixtures, active gates, accessible route, passenger state, and queue state take precedence over scenery. Roofs must be cut away or selectively hidden above active floor; scenery, mist, bloom, and particles cannot obscure authored cells or state.
- The content layout and fixture definitions remain authoritative for legal cells, footprints, blocked cells, routes, access points, queues, gates, and expansions. Presentation meshes, colliders, color, animation, and VFX never change simulation behavior or encode mechanics on their own.
- Use stable uppercase `asset_id` values in the manifest and as asset basenames. Variant names append documented uppercase snake-case suffixes. Proposed IDs in detailed specifications are proposals only; they are not gameplay, fixture, layout, save, or content IDs until explicitly integrated into those systems.
- Do not treat generated concept images as production assets, textures, gameplay evidence, or proof of engine performance. Any concept remains a reference until independently authored/prepared, imported, and accepted.

### Reusable families and integration boundaries

| Family | Required integration contract |
|---|---|
| Terminal architecture | Reusable grid-snapped floors, wall bays/openings, beams, columns, arches, buttresses, quay/dock edges, ramps, rails, canopies, roofs, windows/doors, practical lights, signage, and scenic landmarks. Five authored terminals share the kit and vary only through approved layout and stage dressing. Base layouts remain 12×8 cells (18×12 m); east-wing stages add 2×8 cells (3×12 m) each, to 14×8 and 16×8. Align authored grid content at 1.5 m/cell and 1 m/world unit. Lower-left grid origin; +X follows layout X and +Z follows layout Y from entrance toward far gates. Verify exact content-data placement before authoring each module. |
| Fixtures and props | Preserve existing `FIX_*` identities, footprint, placement origin, service front/access point, and logical behavior. Distinguish functions by silhouette and labeled UI, never decorative geometry or color alone. Queue Rails retain physical placement and logical queue semantics from content data; rail geometry does not create passenger navigation cells. |
| Vessels | Preserve `VESSEL_SKIF`, `VESSEL_COASTER`, and `VESSEL_FERRY`, documented waterline/mooring datum, class silhouette, authored livery, and timetable-only motion. Exterior size, visible seating/passengers, gangway, or hull collision never alter capacity, boarding, schedule, gate assignment, or simulation hash. |
| Characters and animation | Preserve `CHAR_PASSENGER_BASE`, `CHAR_PASSENGER_VARIANTS`, attendant IDs, and passenger profile identities. Shared rig/bounds; visual profiles and accessories do not encode mechanics. Grid simulation owns position; root motion is disabled for travel. Waiting/service animations play at logical markers without reserving or blocking navigation cells. Attendants remain optional ambient dressing. |
| VFX and feedback | Use the existing `VFX_*` identities and named event/state contracts in the VFX manifest. Effects have a reduced-motion static alternative, remain readable at default zoom, and never hide cell, route, passenger, service, gate, warning, or queue information. No visual effect changes authoritative state. |
| Audio | Use stable `AUD_*` identities and event mappings in Audio Design. Provide visual equivalents for important information; cues never carry required information alone. Separate UI, service, vessel, environment, music and ambience buses as specified; preserve pause/mute behavior and avoid masking critical cues. Source masters and runtime encodings follow the audio specification. |
| UI, icons, and maps | Retain current `UI_*` identities, content values, accessibility semantics, and layout. Vector-first icons; critical meaning is conveyed by icon/shape/pattern plus text or label, not hue alone. Maintain scalable typography and contrast criteria; full layout details remain owned by UI/UX Design. Network map remains a distinct lightweight view, not a second live terminal scene. |

### Common asset build and acceptance contract

- Record for every model its source and runtime path, scale, dimensions/footprint, orientation, named pivot, material/texture dependencies, UVs, animation, collision, LOD, import settings, dependencies, provisional performance target, variants, acceptance criteria, validation procedure, and evidence status in the manifest.
- Create and revise Last Stop Market models through Blender MCP on a project-owned file with a recovery copy. Verify the live connection and file before edits. If unavailable, stop modeling and report the blocker. Keep local AI out of routine model production. Use approved scene and standalone references. Preserve hierarchy and named pivots. Target Unity Y-up and +Z terminal-forward with import scale 1.0. Check axes, silhouette, materials and animation in muted gameplay. Replace temporary geometry before acceptance.
- Architectural modules use lower-left cell-corner pivots unless their detailed specification defines a mount/edge datum; fixtures use placement pivot, characters ground center, vessels documented mooring datum. Rotation is in 90-degree increments for grid modules. Keep collision proxies simple and outside legal walk/service-access cells; visual geometry never owns walkability.
- Use shared atlases/material variants and URP-compatible opaque structural materials. UV0 supports the intended atlas; static architecture has non-overlapping lightmap UV1. Reserve transparency for approved glazing, water, route overlays, and compact effects. No stacked transparency or large emissive surface over the play floor.
- Apply LODs only where the fixed camera and measurements justify them. Do not copy provisional per-asset triangle counts, texture sizes, draw-call ceilings, material counts, animation counts, or scene budgets into release guarantees. The current performance specification is an unprofiled planning target; runtime profiling on a named target PC is required before any budget is considered validated.
- Validate source geometry, normals, topology, scale, orientation, pivot, UVs, material links, animation, collision, and LOD; compare occupied footprint and access against content data; then import and inspect in the actual Unity target. Check the busiest authored layout with maximum legal population, fixtures, vessels, UI, and effects. Record actual evidence and reject route obstruction, unreadable state, failed imports, or measured budget regressions.

## Terminal package inventory

| ID | Stage | Required environment and functional additions | Layout target |
|---|---|---|---|
| ENV_TINBELL | Tinbell Pier | Timber hall shell, dock entry, ticket desk, one gate, basic logical queue display and sign set | Initial 12 × 8 cells; expansion stages reach 14 × 8 and 16 × 8 |
| ENV_SLATE | Slate Steps | Shared hall kit plus cliff wall, landing, compliant ramp, handrails, information point, and Queue Marshal policy | Initial 12 × 8 cells; expansion stages reach 14 × 8 and 16 × 8 |
| ENV_GULL | Gull Market | Shared kit plus market wing, parcel counter/lockers, stock room, ticket kiosk, independent service provider, and Stock Runner policy | Initial 12 × 8 cells; expansion stages reach 14 × 8 and 16 × 8 |
| ENV_DRIFTWOOD | Driftwood Quay | Shared kit plus exposed dock edge, covered walkway, weather shelter, multiple logical service queues and overlapping timetable departures | Initial 12 × 8 cells; expansion stages reach 14 × 8 and 16 × 8 |
| ENV_LANTERN | Lantern Harbor | Shared kit plus two gates, central Dispatch Board, and fifth network node | Initial 12 × 8 cells; expansion stages reach 14 × 8 and 16 × 8 |

All five authored terminal layouts begin at 12 × 8 cells. The two optional east-wing stages add 16 legal cells each, reaching 14 × 8 and 16 × 8. Show campaign scale through the network map, additional routes, commissioned terminals, useful build slots, and denser but readable operation. Expansion adds no hidden service throughput; each new footprint needs valid routing and step-free paths.

## Complete asset inventory

| Group and IDs | Required assets and variations | Technical target and acceptance |
|---|---|---|
| Environment modules: ENV_FLOOR, ENV_WALL, ENV_ROOF, ENV_BEAM, ENV_WINDOW, ENV_DOOR, ENV_RAMP, ENV_RAIL, ENV_CANOPY, ENV_LIGHT, ENV_CLIFF, ENV_COVER | Modular floors, walls, roof sections, columns, openings, ramps, railings, canopies, practical lights, Slate cliff/landing and Driftwood weather-cover modules; shared across stages with functional variants | 1.5 m grid alignment; 1 m world units; modular pivots at cell corners; simple collision; 2 LODs for roof/shell when off-screen distance warrants; UV0 and lightmap UVs; 2K shared terminal atlas, 1K props; no required unique 4K textures |
| Service fixtures: FIX_TICKET_DESK, FIX_TICKET_KIOSK, FIX_INFO_POST, FIX_MARKET_COUNTER, FIX_PARCEL_LOCKER, FIX_BENCH, FIX_QUEUE_RAIL, FIX_QUEUE_MARSHAL, FIX_STOCK_RUNNER, FIX_DISPATCH_BOARD, FIX_GATE_B, FIX_STOCK_RACK | Readable models per function: Queue Marshal policy plaque; Stock Runner par/transfer panel; Dispatch Board with departure/gate policy and token count; second numbered gate; warehouse stock rack; ticket and parcel kiosks; market/parcel/bench/queue fixtures. Queue Rails are physical 1×2 fixtures that add two logical waiting positions to one explicitly targeted adjacent provider; they do not define passenger cells. | 500–3,000 triangles for common fixtures; up to 5,000 for hero board; footprint and access-point metadata match content data exactly; origin at placement pivot; 1K shared atlas; no decorative collision blocking a route; status text/icons remain legible at default zoom |
| Vessels: VESSEL_SKIF, VESSEL_COASTER, VESSEL_FERRY | Distinct ferry silhouettes and route liveries for authored timetables; vessels arrive and depart on schedule and are never owned, assigned, or retimed by the player | 8,000–18,000 triangles each; waterline and mooring pivots documented; LODs at 20 m and 40 m; 2K shared vessel atlas; dock collision proxy is separate from hull render mesh |
| Passengers: CHAR_PASSENGER_BASE, CHAR_PASSENGER_VARIANTS | Shared rig with 8 visual profiles and 3 body/build variations; five floating local arrival bodies, readable bags and group silhouettes where the service rules depend on them | 1,500–3,500 triangles per character; shared 1K atlas and skeleton; ground pivot; no need for individually unique face textures; accessibility markers cannot rely on outfit color |
| Environmental attendants: CHAR_ATTENDANT_BASE, CHAR_ATTENDANT_VARIANTS | Optional ambient human attendants for visual life only; no role assignment, payroll, task state, or simulation effect | 2,000–4,000 triangles; reuse passenger rig where practical; never use an assignment marker or communicate a gameplay state |
| Animation: ANIM_PASSENGER, ANIM_ATTENDANT, ANIM_VESSEL | Passenger idle, grid-driven walk, waiting-at-service, service, receive item/ticket, board, exit; attendants use ambient idle/wave only; vessels arrive, moor, load, and depart on authored timetable. Waiting is presentation at a logical service marker; passenger animation never reserves or blocks a navigation cell. | Shared clips; 24–30 fps source clips; root motion disabled for grid-driven travel; animation never changes authoritative position or queue state |
| Signs and UI: UI_ICON, UI_MARKER, UI_TERMINAL_MAP, UI_HUD, UI_WAREHOUSE, UI_RELAY | Departure board; service, route and accessibility states; Queue Marshal policy; Stock Runner par and transfer; Dispatch Board policy/order counter; Gate A/B labels; Network Operations contract, focus, Automated/Standby modes, demand/reputation and income; four-branch research; expansion footprint/build slots; Coastal Service Charter's five ordered immutable result slots, each showing all five terminal results, interrupted same-slot resume, new-attempt flow, per-attempt score, and separate best completed medal | Vector-first; 128 × 128 px source icons with 1×/2×/4×/8× export; minimum 16 px normal text at 1080p and a scalable text path; 4.5:1 contrast for body text and 3:1 for large text; each meaning has icon/shape plus label or pattern |
| Placement and state effects: VFX_ROUTE, VFX_QUEUE, VFX_PLACEMENT, VFX_TICKET, VFX_BOARDING, VFX_DISPATCH, VFX_UPGRADE, VFX_UNLOCK, VFX_WEATHER, VFX_STOCK_TRANSFER, VFX_VESSEL_WAKE | Legal/invalid footprint, route preview, authoritative logical queue positions and overflow count, service completion, valid Reroute/Priority Call confirmation, gate assignment/exception, warehouse transfer, exposed-cell weather delay, cover upgrade, purchase, campaign unlock, missed/at-risk alert, and a short timetable-bound wake during vessel arrival/departure. Queue and wake overlays must not suggest passenger-cell occupancy or crowd-blocking navigation. | Mostly unlit URP particles or vector overlays; no effect obscures floor cells, passenger silhouettes, gates, or labels; consistent shape and timing with UI state; reduced-motion mode has static alternatives |
| Audio: AUD_THEME, AUD_TERMINAL, AUD_SERVICE, AUD_QUEUE, AUD_DISPATCH, AUD_UPGRADE, AUD_WEATHER, AUD_STOCK, AUD_RELAY, AUD_SIGNAL, AUD_ACHIEVEMENT_UNLOCK, AUD_RECORD_LANTERN | Shared theme/stems, five ambience beds, service/status cues, Queue Marshal and Stock Runner transitions, dispatch orders/gate assignment, weather/cover, Network Operations and Coastal Service Charter briefing, cycle transition, unresolved same-slot resume and completed-attempt medal cues, local achievement-unlock chime, and a quiet practical-lantern mechanism/ambience source | PCM WAV source masters at 48 kHz/24-bit; mono one-shots, stereo ambience/music; provisional Ogg Vorbis 192 kb/s+ for music/ambience runtime, PCM WAV one-shots; target mix and loop conditions in AUDIO_DESIGN.md. Charter cues distinguish resuming an unresolved slot from starting a new five-cycle attempt; medal cues fire only for a completed attempt. Lantern audio is ambience, never an alert by itself. |
| Promotional: PROMO_CAPSULE, PROMO_TRAILER, PROMO_SCREENSHOTS, PROMO_LOGO | Store capsule, key art, trailer captures, screenshot set, title logo | Create only after gameplay art and title are reviewed; concept mockups may guide composition but may not be represented as runtime captures |

## Geometry, materials, and import conventions

- Retain the editable .blend, reference study, source provenance and review evidence separately from runtime exports. Keep original files and generation records for existing assets, including input images, prompts and settings where applicable. Preserve original import metadata.
- Scale: 1 world unit = 1 m; one proposed layout cell = 1.5 m. Character height target is 1.55–1.95 m; service counter height target is 0.9–1.1 m.
- Pivots: architectural modules at lower-left cell corner; fixtures at their placement origin; characters at ground center; vessels at the documented mooring datum.
- Mesh budgets are per asset at LOD0. Provisional full active-scene pass target: <450,000 visible triangles at the maximum authored passenger count plus the optional ambient-attendant count. This target remains provisional until measured on the named target PC in a release-like build with the target camera and quality settings; confirm maximum populations in campaign data before lock. Performance profiling is still unrun.
- Use URP-compatible opaque materials for structural meshes. Keep transparent materials to windows, water, route overlays, and small effects; avoid stacked transparent geometry over the operational floor.
- Use shared texture atlases and material variants. Target no more than 12 material instances visible per terminal, excluding UI.
- Lightmap UVs are required for static structures; dynamic passenger and ambient-attendant meshes use shared lit materials. Static occluders must not hide path feedback.
- Use simplified grid colliders for terminal walls and fixture occupancy. Render geometry never determines walkability; the validated content grid does.
- Use LODs for roofs, landmarks, and vessels only where the fixed camera and measured profiling justify them. Do not add LOD complexity to tiny fixtures that remain the same size at all allowed zoom levels.

## Asset production and validation

Every asset record must contain stable ID, purpose, source file, runtime file, scale, pivot, dimensions/footprint, material/texture dependencies, animation/collision/LOD needs, import settings, terminal dependencies, performance target, and acceptance evidence.

For each imported model:

1. Check scale, orientation, pivot, normals, topology, UVs, material links and collision proxies in the editable source through Blender MCP. Verify the exported geometry and mark uncovered checks unverified.
2. Confirm cell alignment, occupied footprint, service access point, and camera silhouette against content data.
3. Import into the actual Unity project without modifying unrelated scene or asset metadata.
4. Inspect the asset in its target terminal and verify lighting, shadows, readability, animation, and interaction bounds.
5. Profile the busiest authored terminal with peak passengers, optional ambient attendants, active effects, and timetable-driven vessels.
6. Record the check result and reject assets that break routes, obscure state, or exceed the measured budget.

Generated concepts are mood and composition references only. The image tool/model version and account terms must be recorded for any new generation. Generated images are not meshes, textures, animation, approved production assets, or proof of engine performance.

## Acceptance criteria

- Every fixture and gate silhouette is distinguishable at default view and at 1280 × 720.
- All five terminals visibly differ through functional layout and stage modules, not decoration alone.
- The accessible route, passenger state, logical queue positions/capacity and overflow, automation policy, and dispatch state remain identifiable without color alone; queue presentation never implies passenger-cell occupancy or crowd blocking.
- Campaign visuals show one to five network nodes across progression; each commissioned terminal starts at 12 × 8 and may grow through visible 14 × 8 and 16 × 8 stages.
- Network Operations visuals identify the active contract, focus terminal, remote Automated or Standby mode, reputation tier, capped demand, active-cycle income, and current bottleneck without implying passive/offline earnings.
- Expansion visuals show the two functional east-wing stages, +16 legal cells per stage, one additional pair of build slots per stage, and valid step-free paths. Do not depict an unexplained service-throughput bonus.
- Research visuals distinguish Passenger Flow, Commerce, Automation, and Network branches; show purchase levels, prices, unlocks, stacking caps, synergies, and affected terminals from data.
- The Queue Marshal plaque distinguishes Shortest Wait, Earliest Departure, and Step-Free First; the selected policy is readable without color alone.
- The Stock Runner asset/UI shows par level, available warehouse stock, destination, and transfer amount; it never depicts the fixture buying stock.
- The Dispatch Board, Gate B, warehouse rack, weather-exposed cells, covered walkway, five-node network map, three Network Cycle contracts, reputation/demand cap, two expansion stages, and five-cycle Coastal Service Charter each have a visible state and a labeled asset/UI ID.
- Coastal Service Charter UI presents exactly five ordered, immutable result slots per attempt, with all five terminal-cycle results visible in every slot. An unresolved interruption resumes the same slot seed and IDs without settlement; a committed result is final even when its score is poor. Complete the remaining ordered slots before a new full five-cycle attempt can start; there is no mid-attempt abandon/restart. A new attempt uses new cycle IDs while preserving prior settlements, assets, and attempt records.
- Charter results score each attempt independently: network on-time rate is pooled unique on-time people divided by pooled unique generated people across its 25 terminal-cycles; each terminal rate uses the same person-weighted calculation across that terminal's five results. Freeze party membership and counts in each generated manifest, never average per-cycle percentages with different denominators, and never combine results across attempts. Show the best completed medal separately from each attempt's own score and medal.
- Parcel Locker is labeled as a 12 TR unlock, Dispatch Board as a 22 TR unlock, and Regional Signal Network as available only after both 40 TR and `LANTERN_06`; no earlier screen implies these unlocks.
- Asset presentation never implies staff assignment, payroll, player vessel ownership, vessel assignment, or retiming.
- Dispatch UI and feedback cover exactly two order types: Reroute and Priority Call. Show two uses per shift normally and four with the Dispatch Board; invalid orders do not spend a use.
- Ferries follow authored timetables. No asset, marker, or animation implies player ownership, assignment, or retiming.
- Human attendants, if present, remain ambient dressing and communicate no simulated role or task.
- The same fixture footprint and route grid render consistently in planning, live shift, report, and gameplay mockups.
- The busiest authored stage meets the proposed scene budget in the actual target Unity project before that budget becomes a release guarantee.
- Exported models preserve source hierarchy and pivots; missing materials, broken UVs, invalid scale, and asset references fail validation.
- The final screenshot and trailer list contains only verified runtime captures; concept mockups remain clearly labeled.

Numeric mesh and texture values above are provisional starting targets for a small-team stylized 3D game. They are not measured limits and must be measured on the named target PC in a release-like build before they can be treated as passed budgets.
