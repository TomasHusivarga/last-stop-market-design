# Spectral River Harbor — Architectural Kit Specification

**Scope:** Modular terminal architecture for the five authored Last Stop Market terminals.

**Direction status:** This document applies the selected Spectral River Harbor direction for architectural kit planning: supernatural crossings in the afterlife, angular stylized low-poly Gothic maritime forms, deep navy/slate/stone, spectral cyan/teal, and warm amber. It does not approve any generated or modeled asset, production schedule, or Unity integration. The [Art Direction Bible](ART_DIRECTION_BIBLE.md) is the governing visual authority.

**Evidence status:** Design and geometry targets below are authored or provisional as individually labeled. No kit asset described here has been produced, imported, or runtime-validated.

## 1. Visual and functional contract

The harbor is a calm, uncanny public transport network: spirits arrive, register, wait, and board on authored ferry schedules. Architecture should make those operations legible before decorative detail. Use original pointed arches, clustered piers, buttresses, lantern brackets, quay edges, and ferry-terminal silhouettes. Treat the supplied Spectral River Harbor reference sheet as direction for broad shape, material, and color relationships only. Do not trace, copy, redistribute, or reproduce its reference photographs, game art, or individual compositions.

| Visual layer | Direction |
|---|---|
| Primary forms | Angular, low-poly Gothic maritime construction: pointed arch profiles, clustered columns, stepped buttresses, heavy stone piers, compact towers, timber decking, simple canopy planes. Prefer a few large readable planes and strong silhouettes over dense ornament. |
| Shared palette | Deep navy for water and distant mass; slate and cool stone for structure; weathered timber and restrained oxidized bronze for dock hardware; spectral cyan/teal for spirits and supernatural signals; warm amber for practical lanterns and selected critical operations. Never encode a required state by hue alone. |
| Surface response | Matte, slightly worn stone; dark painted or aged timber; restrained bronze; spectral effects limited to compact emissive elements. Keep structural meshes opaque. Reserve transparency for windows, water, route overlays, and small effects under the existing art requirements. |
| Silhouette priority | At default fixed elevated three-quarter orthographic view, the floor outline, entrance, service fixtures, Gate A/B, accessible route, and queue state read first. Towers, shrine, ruins, and roof ornament sit at the perimeter or background. |
| Mood | Atmospheric, quiet and welcoming; supernatural, not horror. Use mist and emissive accents only where they do not obscure grid cells or operation state. |
| Composition | Roofs cut away or selectively hidden above the operational floor. Do not use depth of field, heavy bloom, blur, camera shake, or busy particles to sell the setting. The terminal camera and separate flat network map remain unchanged. |

The fiction adds no soul-processing service, exploration, combat, staff role, vessel ownership, passive income, or additional terminal. A registration shrine is a landmark and wayfinding frame only; service behavior remains defined by existing fixtures and content data. An embarkation arch dresses a gate already authored in the layout; it does not add a gate, boarding capacity, route, or departure.

## 2. Authoritative grid and placement envelope

The current [world design](../07_World_Design/WORLD_DESIGN.md), [content layouts](../06_Progression_and_Content/content_database.json), and [asset requirements](../10_Asset_Requirements/ASSET_REQUIREMENTS.md) all support a nominal 1.5 m × 1.5 m cell and a 1 m world unit. Each base terminal is 12 × 8 cells (18 m × 12 m); the two authored east-wing stages add 2 × 8 cells (3 m × 12 m) each, reaching 14 × 8 and 16 × 8. This specification uses that supported scale. The content data remains authoritative for floor, buildable, blocked, exposed, entrance, gate, fixture, and expansion cells.

**Coordinate convention:** Asset source orientation follows the manifest's Unity Y-up, +Z terminal-forward convention. For terminal assembly, +Z follows increasing layout Y, from the authored entrance edge toward the far gate edge; +X follows increasing layout X. The architectural grid origin is the lower-left floor-grid origin. A cell pivot is its lower-left corner unless its existing manifest record names a more specific pivot. Rotate supported pieces in 90-degree increments. Do not recenter terminal modules around a visual landmark.

### Authored base layouts to preserve

| Stable layout ID | Terminal | Entrance | Authored gate cells | Fixed layout constraints |
|---|---|---|---|---|
| `layout-tinbell-12x8` | Tinbell Pier | `dock-entry` (5,0) | `gate-a` (6,7) | Straight starter hall; one far gate. |
| `layout-slate-12x8` | Slate Steps | `dock-entry` (5,0) | `gate-a` (5,7) | Fixed structural piers block (5,3) and (5,4); routes pass around them. |
| `layout-gull-12x8` | Gull Market | `dock-entry` (5,0) | `gate-a` (6,7), `gate-b` (10,7) | Fixed parcel-shelf cells block (3,3) and (8,3); Gate B stays inactive until its fixture is installed. |
| `layout-driftwood-12x8` | Driftwood Quay | `dock-entry` (5,0) | `gate-a` (6,7), `gate-b` (4,7) | Exposed crossing covers columns x=4–6 at y=2–6. Preserve the west-lane step-free route and authored covered-walkway placements. D-051's Gate B cell is (4,7). |
| `layout-lantern-12x8` | Lantern Harbor | `dock-entry` (5,0) | `gate-a` (3,7), `gate-b` (9,7) | Fixed structural piers block (5,3) and (6,3); preserve the two separated gate approaches. Gate B stays inactive until installation. |

Do not silently edit or approximate stable IDs, coordinates, occupied footprints, or placements in `content_database.json`. Do not add a blocked cell, path destination, build slot, fixture, service access point, or exposed/covered cell through architectural decoration. Fixed obstructions may receive architectural dressing only when its mesh and collider remain within the already-authored obstruction. East-wing modules align with the data-authored extension; each stage adds exactly 16 legal cells and one functional fixture/build-slot pair and grants no implicit throughput.

### Clearance and access invariants

- The content grid and fixture definitions own walkability, occupied cells, entrance/gate destinations, service access points, and legal placement. Render meshes never become route authority.
- Preserve the required four-neighbour route graph from `dock-entry` to every active gate and each required service access point. Maintain the continuous step-free route required by the layout and operation. Test the authored route before and after each optional dressing or fixture placement.
- Keep wall, quay, pillar, buttress, rail, banner, stair, and canopy colliders out of walk cells and service access points unless the underlying cell is already blocked or the authored fixture occupancy explicitly allows it. Queue Rails remain the separate 1×2 `FIX_QUEUE_RAIL` behavior with a 1×1 physical placement; their two logical queue positions never become passenger floor cells.
- Ramps and landings use `ENV_RAMP`; the final gradient remains subject to accessibility review. Decorative stairs may frame a route but cannot be its only connection. Never add a sill, stair, kerb, swinging door, rail, or raised threshold across a required step-free cell.
- There is no approved physical passenger-clearance width beyond the authored cell/path contract. Do not infer a new route width from an arch or rail model; confirm any opening against the actual required cell footprint. The manifest's 1.8–2.2 m door-clear-width target is provisional and must not be forced into a one-cell opening by reducing the authored route clearance.
- Keep service fronts and their access points visible and reachable. Do not let scenery imply that queue rails contain or block passenger movement; waiting and overflow are logical FIFO states, not occupied navigation cells.
- Preserve the fixed terminal camera: at default zoom the full current floor and all gates remain visible. Background towers, bridge silhouettes, ruins, and shrine masses stay behind or beyond the playable boundary and do not conceal route feedback, service fronts, people, queue overlays, or gate labels.

## 3. Shared modular kit

`asset_id` names already present in the [asset manifest](../10_Asset_Requirements/ASSET_MANIFEST.csv) are stable and must not be renamed. New uppercase IDs in this table are **proposed asset IDs**, not existing manifest or gameplay IDs; add them to the manifest before production and do not use them as fixture, layout, service, save, or content IDs. `_VARIANT` suffixes identify art variants of the stable base asset ID.

| Module / stable asset ID | Target footprint and function | Pivot and connections | Collider and route rule | Provisional LOD0 target |
|---|---|---|---|---|
| Floor tile — `ENV_FLOOR` | 1×1 cell, 1.5 m square; base, edge, corner, weather-marked, and dock-deck surface variants. | Lower-left cell corner; edge/corner sockets on 90° sides. | Static proxy only on non-walkable edges; no collision on walkable floor. Grid data owns walkability. | 0–300 triangles/tile (manifest target). |
| Quay platform — `ENV_PLATFORM` (proposed) | 1×1 to 2×2 edge plinth or scenic raised quay lip. No new traversable floor or buildable area. | Lower-left cell or edge corner; snap to quay/floor datum. | Non-walkable scenic geometry outside authored walk cells. If it touches a route boundary, keep its upper edge flush or outside the route. | 300–1,500 triangles/module. |
| Timber pier — `ENV_DOCK` (proposed) | 1×1 deck tile; 1×2 and 1×4 repeatable edge runs; end, corner, and post variants. Walkable only where matched to an authored floor cell. | Lower-left cell corner; open-ended N/E/S/W deck seams. | Simple static proxy only outside floor walk cells; no gaps over authored walkable cells. | 300–1,200 triangles/tile or segment. |
| Stone quay — `ENV_QUAY` (proposed) | One 1.5 m edge bay per straight/corner/end segment; retaining wall, coping, mooring ring, and edge cap. | Edge-cell corner; keyed left/right/corner joints; align to water-side boundary. | Static proxy remains outside floor cells and authored gate approaches. | 300–1,500 triangles/segment. |
| Shell wall — `ENV_WALL` | One 1.5 m bay, 3.0 m wall-height target; solid, opening, return, cutaway edge. | Wall-base cell corner; same-height bay joins and 90° corners. | Simple static proxy outside walk cells. A render opening must not change the layout graph. | 300–1,500 triangles/bay (manifest target). |
| Pointed arch — `ENV_ARCH` (proposed) | One or two wall bays; pointed Gothic opening, complete pier/arch, half-span, corner return, and lintel variants. Use as wall opening or landmark trim. | Opening lower-left; keyed springline and adjacent wall-bay sockets. | Decorative collision stays within the wall obstruction; leave the complete authored route opening clear. | 800–3,000 triangles/arch assembly. |
| Clustered column — `ENV_COLUMN` (proposed) | One 1×1 visual support footprint; paired and triple shafts, shared capital/base, standalone and wall-integrated variants. | Base-center aligned to the authored blocked cell or perimeter support datum. | May occupy only the already-blocked/fixed support cell; no new blocked or buildable cell. | 500–1,800 triangles/column assembly. |
| Buttress — `ENV_BUTTRESS` (proposed) | One 1×1 perimeter support bay with shallow, standard, and corner returns. | Lower-left edge-cell corner; wall socket at base and springline. | Static proxy outside walk cells; cannot intrude into a required route or fixture access point. | 500–1,800 triangles/buttress. |
| Structural beams — `ENV_BEAM` | 1.5 m increments, 0.15–0.30 m cross-section; stone, timber, corner, and support variants. | Base-center (manifest); repeatable ends and right-angle joins. | Simple proxy outside walk cells; leave cell occupancy to content data. | 100–800 triangles/beam (manifest target). |
| Handrail / barrier — `ENV_RAIL` | 1.5 m edge bay; end cap and corner. Handrail height target 0.85–1.0 m. Queue capacity uses separate `FIX_QUEUE_RAIL`. | Base post snapped to cell edge; post sockets at segment ends. | Simple static proxy stays outside walk cells and access paths. | 150–900 triangles/bay (manifest target). |
| Ramp and landing — `ENV_RAMP` | 1×1 cell connector modules, straight run, turn, landing, edge pair; actual route length is authored by layout. | Ramp-entry cell corner; match adjoining floor elevations without a step. | Simple proxy outside route cells; continuous step-free route. Final gradient requires accessibility review. | 400–1,800 triangles/module (manifest target). |
| Decorative stair — `ENV_STAIR` (proposed) | 1×1 or 1×2 scenic side stair, landing edge, and return. It is not a route requirement or simulation destination. | Lower-left base corner; connect only to scenery or a ramped landing. | No collider in required route; never substitute for `ENV_RAMP`. | 400–1,500 triangles/segment. |
| Scenic bridge — `ENV_BRIDGE` (proposed) | 1×2 to 1×4 background span with two end abutments; silhouette only unless all deck cells already exist as authored floor. | Lower-left deck-cell corner; repeatable straight spans and abutment sockets. | No new playable crossing, floor, route, gate, or water-navigation mechanic. Collider only if it is explicitly placed on existing walkable cells. | 1,000–5,000 triangles/span. |
| Roof and canopy — `ENV_ROOF`, `ENV_CANOPY` | 1.5 m bays; gable/eave/flat junctions; market awning, covered walkway, shelter. `ENV_CANOPY` retains the four-segment per-terminal maximum. | Cell corner; ridge/eave and edge sockets. | Supports sit beyond walk cells; roof is cut away/hidden over operations. Coverage must match authored covered cells exactly. | Roof 500–2,500 triangles/bay; canopy 500–2,500/module (manifest targets). |
| Window and door — `ENV_WINDOW`, `ENV_DOOR` | 1.5 m window bay within target 3.0 m wall; hall opening, dock threshold, and service door. | Opening lower-left; keyed to `ENV_WALL`. | Simple static proxy outside walk cells; no threshold or door swing may reduce required route clearance. Transparent glazing is limited to one shared material. | Window 300–1,500; door 300–1,200 triangles (manifest targets). |
| Tower — `ENV_TOWER` (proposed) | 2×2 scenic footprint, with low quay turret, narrow signal tower, and roof-cap variants. Keep outside the operational floor or inside already blocked scenery bounds. | Lower-left footprint corner; optional wall/roof sockets. | Non-interactive background object; static proxy cannot overlap route/buildable cells. | 3,000–10,000 triangles/tower. |
| Practical lantern — `ENV_LIGHT` | Grid/post/wall-mounted light at 2.2–3.0 m target mount height; harbor post, pendant, wall bracket, on/off variants. | Manifest mount pivot; compatible wall and post sockets. | Small static proxy outside routes; light state is supplementary, never the only state cue. | 100–700 triangles/fixture (manifest target). |
| Banner — `ENV_BANNER` (proposed) | One 1×1 mounting bay; short/long, still, and authored event-state graphic variants. | Wall/post mount pivot; compatible beam and lantern bracket. | No cloth collision in walk cells; no animated sweep across routes or UI. | 200–900 triangles/banner. |
| Ruin / monument — `ENV_RUIN` (proposed) | 1×1 to 2×2 background ruin fragment, memorial stone, or broken arcade; small clusters assemble from repeats. | Lower-left scenic-cell corner; shared stone joints. | Static scenery only, outside paths and sightlines to operational objects. | 500–3,000 triangles/module. |
| Registration shrine — `ENV_REGISTRATION_SHRINE` (proposed) | 2×2 perimeter landmark with shallow alcove, pointed canopy, and spectral focal lamp. It is purely environmental dressing. | Lower-left scenic footprint corner; modular arch/base sockets. | No service collider or added interaction. Keep clear of the active entrance, services, and access route. | 4,000–12,000 triangles/landmark. |
| Embarkation gate dressing — `ENV_EMBARKATION_GATE` (proposed) | One authored gate cell with paired posts and pointed arch. A/B silhouette and label supports share one assembly. | Lower-left gate-cell corner; align exactly to existing `gate-a` / `gate-b` cell. | Overlay only. Boarding behavior, reachability, and capacity remain owned by existing gate data and `FIX_GATE_B`. | 1,500–5,000 triangles/assembly. |

The triangle ranges for existing assets come from their current manifest rows. Ranges for proposed additions are design targets for individual LOD0 meshes, not measured budgets. Use UV0 for the shared terminal atlas and non-overlapping UV1 lightmap coordinates on static architecture. Start with the existing 2K shared terminal atlas and 1K prop atlas; avoid unique 4K textures. Keep the whole active scene within the current provisional integration ceilings of <450,000 visible triangles, ≤250 visible draw calls before shadow passes, ≤512 MB resident texture data, ≤100 active passenger/fixture animation instances, and ≤12 visible terminal material instances excluding UI where the manifest sets that terminal cap. These are unprofiled targets, not validated results.

### Material and construction rules

- Build stone, timber, bronze, roof, and painted variants from shared atlases and material variants. Preserve a small consistent bevel language and angular low-poly facets across wall, arch, column, buttress, dock, and monument modules.
- Structural stone and timber use opaque URP-compatible materials. Windows may use one restrained glazing material; water, route overlays, and small spectral effects follow their existing systems. Avoid stacked transparency and scene-wide emissive surfaces.
- Share atlas texel density within the terminal set. Use UV seams on logical stone/wood joints, keep lightmap UVs non-overlapping, and avoid texture noise that makes the route grid disappear.
- The mesh is presentation. Use simplified colliders only for intended physical boundaries; the content layout continues to own navigation, placement, exposed weather, service, and gates.

## 4. Functional fixture presentation and prefab boundaries

Use the stable manifest IDs for service and upgrade fixtures. The model communicates the existing function; the content and economy data supply instance ID, footprint, access point, costs, policies, and active state.

| Stable fixture asset ID | Presentation and placement boundary |
|---|---|
| `FIX_TICKET_DESK`, `FIX_TICKET_KIOSK` | Distinct counter and self-service silhouette; front access stays on the data-authored cell. Do not imply different boarding rules. |
| `FIX_INFO_POST` | Upright readable information marker; distinguish shape and signage from ticket service. |
| `FIX_MARKET_COUNTER`, `FIX_PARCEL_LOCKER` | Separate stall/locker silhouettes and product marks. Optional sales and parcel service remain optional. |
| `FIX_BENCH` | 1×1 maximum target; place outside required route and queue-rail footprint. Ambient waiting does not reserve a navigation cell. |
| `FIX_QUEUE_RAIL` | Physical 1×1 placement, data-linked to its adjacent provider; +2 logical queue positions only when the authored fixture effect is active. Do not draw queue slots as floor squares occupied by people. |
| `FIX_QUEUE_MARSHAL` | Policy plaque distinguishes Shortest Wait, Earliest Departure, and Step-Free First by icon/shape and label as well as color. No additional policy is invented here. |
| `FIX_STOCK_RUNNER`, `FIX_STOCK_RACK` | Communicate owned-stock transfer and warehouse storage only. Never depict automatic purchasing or an off-screen replenishment action. |
| `FIX_DISPATCH_BOARD` | Hero board displays the existing departure/gate policy and token state. It does not create dispatch types beyond Reroute and Priority Call. |
| `FIX_GATE_B` | Separate number/shape from Gate A. Existing prelaid Gate B stays visually recognizable but inactive until installation; installation does not move its authored cell or create a route. |

### Reusable prefab boundaries (design targets)

| Prefab boundary | Contents | Must remain outside this prefab |
|---|---|---|
| `PF_ENV_TERMINAL_SHELL_SHARED` | Floor edge/trim, shell walls, beams, openings, roof/canopy cutaway groups, shared material bindings. | Fixture gameplay logic, navigation graph, service queue, gate state, generated labels, and authored cell data. |
| `PF_ENV_TERMINAL_[TINBELL/SLATE/GULL/DRIFTWOOD/LANTERN]` | Shared shell plus the named terminal's fixed architectural dressing and landmark set. Data layout supplies fixed cells and routes. | New layout coordinates, invented build slots, added services, or gate activation policy. |
| `PF_ENV_EAST_WING_STAGE_1`, `PF_ENV_EAST_WING_STAGE_2` | One 2×8 cell visual/floor extension each, corner/edge joins and landmark continuation. | Expansion purchase rule; legal cells and functional slot pair remain the content/economy data contract. |
| `PF_ENV_LANDMARK_[TERMINAL]` | Registration shrine, tower, ruin, banners, and other non-interactive landmark dressing for that terminal. | Service behavior, queue behavior, player interaction, or path authority. |
| `PF_FIX_[ASSET_ID]` | One reusable fixture model/material/collider boundary for an existing stable `FIX_*` ID. | Duplicate content/economy values, duplicate simulation logic, or a second footprint authority. |
| `PF_ENV_GATE_DRESSING_[A/B]` | Arch/posts/label framing for a gate cell. | Gate queue, boarding, assignment, or capacity logic. |

These names reserve clear assembly seams; no Unity prefabs or hierarchy have been created or validated by this specification. A terminal-specific prefab must reuse the shared modules and preserve the authored layout, rather than baking a new grid or duplicated service logic into its mesh hierarchy.

## 5. Terminal identity and landmark variation

All five terminals use the shared stone/quay, pointed-arch, column, buttress, rail, ramp, canopy, window, lantern, and signage language. Local identity comes from the current terminal's functional layout, material balance, fixed structures, weather state, and a small landmark silhouette—not a separate asset universe.

| Stable terminal asset ID | Shared-kit variation | Landmark composition | Functional/readability guard |
|---|---|---|---|
| `ENV_TINBELL` | Compact timber-and-stone starter crossing; weathered dark dock boards, restrained blue service accents, one low arch and small lanterns. | Small registration marker/shrine beside the hall edge; keep the open straight sightline. | Entrance (5,0) to Gate A (6,7) remains easy to follow; preserve one-gate opening-stage read. |
| `ENV_SLATE` | Cool slate stone, clustered fixed pier pair, pointed arcade and amber/yellow wayfinding accents. | Cliff-edge wall/landing with visible compliant ramp and handrail; stone arch frames the shared concourse. | Preserve blocked cells (5,3) and (5,4), routes around both sides, the narrow central aisle, and reachable information/ticket access. |
| `ENV_GULL` | Brighter stone-and-timber exchange, restrained ochre/amber awnings, parcel wall and painted dock-number motifs. | Market-facing arcade and compact tower cap above the perimeter shell. | Preserve blocked parcel shelves (3,3) and (8,3), distinct market/ticket/parcel services, and the optional Gate B at (10,7). |
| `ENV_DRIFTWOOD` | Exposed quay in storm slate, rusted timber/bronze hardware, wind flags, storm glazing, warm route lanterns, spectral cyan cover markers. | Low shelter over only authored covered segments; broken quay masonry stays outside the play route. | Keep the three-column exposed crossing visible, preserve the step-free west lane and authored rain effects, and leave Gate B at D-051 cell (4,7). Visual cover must match coverage data exactly. |
| `ENV_LANTERN` | Deep navy hall, warm amber lantern arcade and spectral wayfinding around the central dispatch landmark. | Largest shared-kit shrine/tower silhouette sits behind the play area; a distant-island-light backdrop is optional, static dressing. | Preserve blocked piers (5,3),(6,3), Gate A (3,7), and optional Gate B (9,7); both approaches, labels and Dispatch Board remain readable. |

Do not move entrances, gate cells, service fixtures, blocked piers/shelves, Driftwood cover segments, or East Wing build slots to improve a composition. The layout table in [World Design](../07_World_Design/WORLD_DESIGN.md) and exact records in `content_database.json` resolve any apparent visual conflict.

## 6. State and upgrade presentation

| Existing state or upgrade | Visual response | Rule that must remain visible |
|---|---|---|
| Base terminal | Shared shell plus the terminal's authored starting fixtures and static landmark. | Initial layout is 12×8; the default baseline never depends on a purchase for a 60% campaign clear. |
| `ENV_EAST_WING_STAGE_1` / `east-wing-expansion` | Add one east-side 2×8 (3×12 m) extension with a visible but quiet material seam and one additional build-slot pair. | Final board is 14×8; exactly +16 legal cells; no throughput bonus. |
| `ENV_EAST_WING_STAGE_2` / `second-east-wing-expansion` | Continue the same module family east by another 2×8 strip and build-slot pair. | Final board is 16×8; exactly +16 additional legal cells; preserve old placements and routes. |
| Gate B locked/installed | Keep the gate location legible in both states; use a clear inactive presentation and switch to the authored operational appearance only when `FIX_GATE_B` is installed. | Never imply a new/relocated destination, capacity value, or player-assigned departure. Use runtime-authored text/state, not baked numerical labels. |
| Gate Throughput upgrade | Optional richer boarding marker or paired lantern; only the UI communicates exact capacity. | The mesh never claims a fixed people count. Current master design and performance assumptions conflict on maximum gate load; reconcile authoritative data before profiling. |
| Queue Rails / Queue Marshal | Physical rail appears only at its legal fixture location; policy plaque displays the selected existing policy. | Physical rail/overlays do not depict cell occupancy or route blockage by passenger groups. |
| Stock Runner / Dispatch Board | Small discrete stock indication or board state follows real authored event/UI data. | No extra stock, automatic purchase, dispatch type, or off-screen operation. |
| Driftwood weather/cover | Mark authored exposed and covered cells with shape/pattern and a persistent legend; rain materials may darken stone/timber. | Visual wetness does not create friction or alter routes; only the current authored weather/cell rules change travel delay. |
| Active network/Charter | A restrained signal links the five authored map nodes after committed activity; spectral cues stay on the separate map. | No progress pulse during paused or closed-game time; no added award or fabricated result. |

## 7. Technical targets and evidence labels

| Item | Design target | Evidence class / current state |
|---|---|---|
| Cell scale and hall bounds | 1.5 m cell; 1×1 floor tile; 12×8 base and 14×8/16×8 east-wing stages. | Authored source agreement in world design, content data, and asset requirements; not a Unity import measurement. |
| Architectural pivot | Cell/edge components align to lower-left grid origin or the component-specific pivot in its manifest row. | Authored convention; export orientation and hierarchy still require Blender and Unity checks. |
| Shared texture/material ceiling | Shared 2K terminal atlas; shared 1K props atlas; ≤12 visible terminal material instances excluding UI. | Provisional asset targets; unprofiled. |
| Static lightmap UV | UV0 plus non-overlap lightmap UV1 for static architecture. | Asset requirement; no production mesh inspected. |
| Per-module triangles | Existing module budgets follow their manifest rows; proposed additions use the table's provisional ranges. | Design targets only; no meshes exist to measure. |
| Active-scene ceiling | <450,000 visible triangles, ≤250 visible draw calls before shadows, ≤512 MB resident texture data, and ≤100 active passenger/fixture animation instances. | Performance integration targets; no Unity runtime, named device profile, or trace exists. |
| Camera and visual QA | Default view frames complete playable floor/all gates; inspect at 1280×720 and the fixed default camera; routes and critical state are distinguishable without color alone. | Existing design acceptance criteria; no asset or runtime validation is claimed. |

**Source discrepancy to resolve before performance profiling:** [Master Game Design](../MASTER_GAME_DESIGN.md) states that each gate has 20-person authored base capacity and can reach 28 after Gate Throughput upgrades. The current [Performance Specification](../11_Technical_Architecture/PERFORMANCE_SPECIFICATION.md) bounds its stress workload at two gates with 24 people each. Keep gate architecture and labels data-driven; do not bake a capacity into the model. Reconcile the performance workload with the authoritative current content/economy contract before running or claiming a profile. This visual specification does not choose or change that gameplay value.

## 8. Acceptance and handoff

The kit is ready for production review only when each source/export pair is checked against the following authored criteria. This document does not say those checks have passed.

1. Preserve every stable asset, layout, terminal, fixture, and gameplay ID. Add proposed architectural asset IDs to `ASSET_MANIFEST.csv` before production work; append variants as suffixes under their stable base ID.
2. Verify each mesh's unit scale, axes, pivot, normals, topology, UV0/UV1, material links, assigned footprint, sockets, and simplified collider in its source application.
3. Compare the assembled kit to each exact content layout. Confirm all blocked cells remain blocked only where authored, every active entrance/service/gate remains reachable, and the complete required step-free path stays open.
4. Inspect the terminal at the fixed camera and default zoom, then 1280×720. Confirm full-floor framing, all gates, route path, service frontage, queue state, fixture labels and spectral/amber accents remain distinguishable without color alone.
5. Inspect inactive and active Gate B, both expansion stages, Queue Rail, policy plaque, stock fixture, Dispatch Board, and each terminal landmark. Check that the visual change adds no un-authored mechanic or throughput.
6. Import to the actual Unity project and inspect material response, cutaway roof, lighting, shadowing, occlusion, collider boundaries, and cell alignment. Run route/access and operational QA against the same authoritative layout. Record the Unity version and import evidence.
7. Profile the busiest legal authored terminal on a named target machine in a release-like build using maximum catalog-legal fixtures and authored population. Record measured triangles, draw calls, texture memory, animation instances, and relevant frame time separately from the provisional target.

The existing [QA plan](../14_Quality_Assurance/QA_AND_TESTING_PLAN.md) requires validation of all authored 12×8/14×8/16×8 states and step-free paths; the [performance specification](../11_Technical_Architecture/PERFORMANCE_SPECIFICATION.md) states that profiling has not been run. A layout/schema or design review is not Unity runtime, player, accessibility, or performance validation.

## 9. Source references

- [Master Game Design](../MASTER_GAME_DESIGN.md) — game premise, terminal count, fixed simulation, gates, expansion, and evidence boundary.
- [Project Status](../PROJECT_STATUS.md) — current design, technical, gameplay, commercial, and production states.
- [Art Direction Bible](ART_DIRECTION_BIBLE.md) — shared camera, readability, material limits, and selected visual rules.
- [World Design](../07_World_Design/WORLD_DESIGN.md) — five terminal identities, grid, coordinates, access, and camera envelope.
- [Content layouts](../06_Progression_and_Content/content_database.json) — stable layout, fixture, entrance, gate, exposed-cell, and expansion data.
- [Asset Requirements](../10_Asset_Requirements/ASSET_REQUIREMENTS.md) and [Asset Manifest](../10_Asset_Requirements/ASSET_MANIFEST.csv) — asset IDs, dimensions, pivots, collision, UV, and provisional per-asset targets.
- [QA and Testing Plan](../14_Quality_Assurance/QA_AND_TESTING_PLAN.md) — authored layout, access, fixture, and runtime acceptance gates.
- [Performance Specification](../11_Technical_Architecture/PERFORMANCE_SPECIFICATION.md) — current provisional workload and integration ceilings.
- Visual inspiration: the Spectral River Harbor sheet supplied with this task; retained as a direction reference, not included or reproduced as a distributable asset.
