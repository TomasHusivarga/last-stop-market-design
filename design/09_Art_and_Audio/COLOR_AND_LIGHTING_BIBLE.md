# Color and Lighting Bible — Afterlife River Harbor

**Status:** Approved visual direction for this bible; production palette and rendering implementation remain provisional until reviewed in the target Unity scene. This document applies the owner-approved afterlife river harbor setting to the selected *Last Stop Market* management design. It does not change mechanics, authored data, or accessibility requirements.

## Visual intent

An evening ferry network carries the recently departed across a broad, quiet river toward their next passage. Terminals are working harbor infrastructure: angular Gothic stone, iron ribs, steep roof silhouettes, mooring hardware and clear service fixtures. The river and far bank suggest a larger afterlife without turning the playable hall into a shrine or a conventional reception room. The mood is mysterious, solemn and humane, never horror-driven.

Use a stylized, angular low-poly 3D language with deliberate planar facets, strong silhouettes and a small set of matte materials. Keep forms readable from the fixed elevated three-quarter orthographic management camera. The complete playable floor and gates must remain easy to parse at default zoom as the terminal grows from 12×8 to 14×8 and 16×8. Roofs remain cut away over operational cells. All five terminals share a modular harbor kit; distinctive towers, river edges and skyline shapes stay at the perimeter or beyond the playable plane.

Color and light establish place and hierarchy, while authored icons, labels, shapes and patterns communicate every game state. No passenger need, route, access condition, queue state, automation policy, deadline, resource, or result may depend on hue alone.

## Starting palette

The supplied values are starting swatches, not final material albedos. Keep these names and hexadecimal values intact in concept and implementation references. Validate their appearance under the actual project color space, lighting and display output before treating them as final.

| Palette name | Starting value | Primary role | Use and limits |
|---|---|---|---|
| Underworld Navy | `#101C29` | Deepest structural and interface anchor | River depth, distant silhouette, Gothic iron recesses, shadow-facing structure, and dark UI panels. Keep shadow detail visible; do not make the entire floor this dark. |
| Dark Slate | `#233842` | Secondary structure | Ironwork, roof ribs, door frames, hulls, map links, and deeper stone planes. Separate large forms from Underworld Navy with edge light or value change. |
| Weathered Stone | `#52676E` | Main built environment | Faceted stone walls, piers, quay surfaces, and non-interactive architectural masses. Vary through broad material planes rather than noisy texture. |
| Spectral Cyan | `#23CFCB` | Cool wayfinding and active system accent | River reflections near the dock, route guides, active destination markers and ordinary selected/focus details. Pair with geometry, icons or labels. Do not spread it across every edge or use it as an always-on glow. |
| Spirit Highlight | `#95F8E8` | Highest-value spirit accent | A small number of passenger edge accents, critical active route marks, and top-tier authoritative feedback. Preserve it for clear focal points; avoid large luminous surfaces. |
| Lantern Amber | `#EFAC50` | Practical warm light and attention | Lantern fixtures, localized pools on stone and timber, deadline accents, selected warnings, and useful service points. The source remains visibly attached to a lantern or fixture. Amber does not mean success by itself. |
| Aged Bronze | `#A86B3D` | Warm material and mechanical detail | Mooring rings, fixture fittings, trim, handles and worn hardware. Keep it materially distinct from Lantern Amber; bronze is generally non-emissive. |

Additional neutral or state swatches may be introduced only when needed for a specific surface or color-vision preset. Document each addition with its role and test it in context. Do not quietly replace, rename or reinterpret the starting palette.

## Color roles and state mapping

| Element or state | Color treatment | Redundant cue and acceptance intent |
|---|---|---|
| Environment and distant river | Underworld Navy and Dark Slate establish deep water; broken Spectral Cyan reflections lead toward the dock. Far-bank forms sit lower in contrast than the playable terminal. | A readable shoreline and dock silhouette remain distinct without animated shimmer. Keep reflections out of floor-route patterns. |
| Play floor and walkable routes | Weathered Stone planes with restrained value shifts distinguish the grid, exposed cells and fixed features. Main accessible paths use a continuous contrasting border or surface band plus the authored route pattern. | Floor cells, build slots, exposed areas and step-free paths remain distinguishable in grayscale and at default zoom. Do not make the board a uniformly dark slab. |
| Buildings and fixed structures | Weathered Stone walls with Dark Slate or Underworld Navy structural ribs; Aged Bronze fittings. Use light direction and facet changes to show planes. | Roof, wall, piers and playable floor have distinct silhouettes. Architecture never merges with gates or hides passenger groups. |
| Interactive service fixtures | Keep the surrounding fixture material palette consistent. Spectral Cyan marks selection or active route association; Amber is reserved for a real deadline, warning, or illuminated practical source. | Every fixture has a unique authored silhouette and a text/icon label on selection. Color must not be the only indication that an object is interactive. |
| Passengers and parties | Neutral, readable clothing separated from stone and water; use Spirit Highlight sparingly as a rim or selected-group cue, not as the full passenger body. | Party grouping, selection, service need, access need and destination have shapes, markers or labels. Faces and clothing need not carry operational information. |
| Ferries and vessels | Dark Slate hull mass, limited Weathered Stone or neutral upper planes, Aged Bronze hardware, and a small Spectral Cyan or Amber navigation lamp. | Vessel silhouette and dock connection read at the board edge. Route and timetable remain visible in schedule/UI; hull color does not imply player control or state. |
| Focus and selection | A clear outline plus a persistent focus icon, bracket or label. Spectral Cyan is the normal selected accent. Spirit Highlight may be used for one authoritative active target. | Keyboard/controller focus is visible; selection remains clear with color presets, monochrome and reduced motion. |
| Success and completed service | A brief, local Spirit Highlight or Spectral Cyan response, followed by a persistent check/complete icon and result label. | The actual completion is recorded in the ledger/report. No ambient sparkle implies payment, boarding or a new reward. |
| Warning and deadline | Lantern Amber with a clock, exclamation shape, explicit time/cost text or distinct border pattern. Increase contrast and icon weight as urgency rises; do not rely on a hue change or pulse. | A paused player can identify what is due and why. Critical warnings remain legible without sound or animation. |
| Bottleneck and queue pressure | Dark contrasting queue rail/markers with a repeated stripe, numbered order or compact queue icon; a restrained Amber outline may identify the selected source. | Show affected party count, provider/gate, and cause in text or a linked panel. Do not turn the whole floor red or rely on crowd color. |
| Invalid placement or inaccessible route | Neutral/dark placement ghost with a high-contrast broken outline, cross-hatch and explicit reason label. Avoid green/red-only approval language. | The player sees footprint, cost, route/access consequence and failure reason before commit. No hue-only invalid state. |
| Upgrade and research | Aged Bronze hardware gains a new functional silhouette, clear attached status plate or route-board detail. Spectral Cyan may mark the selected upgrade in UI; Spirit Highlight is not used as a permanent coating. | Communicate the actual capacity, policy, fixture, route or service effect in UI and physical form where applicable. No decorative glow implies an unearned benefit. |
| Automation | The three policies use distinct authored emblems/shapes and labels: Focus, Automated and Standby. Use Spectral Cyan only as a secondary active-state accent; Standby remains legible without dim-color dependence. | Map and terminal panel show state text/icons plus outcomes. Animated motion never stands in for active simulation. |
| Resources | Credits use a coin/token icon and `CR`; Trust uses a distinct seal/mark and `TR`; inventory uses product icons and quantities. Reserve amber/cyan accents for status changes, not the resource identity itself. | Balances, transaction deltas and stock counts are explicit text and icon pairs. The player can distinguish wallet, paid stock cost and settled cycle cash. |
| Milestones and Charter | A completed terminal or milestone receives a persistent seal/check and concise title. The five-terminal Charter uses a five-part route/map motif with one clearly labeled Focus and four labeled Automated states. | Reserve the strongest emission and Spirit Highlight for an authoritative, committed milestone/result. A preview, forecast, unlock offer or uncommitted animation is quieter and labeled as such. |

## Value, saturation and contrast hierarchy

Establish the scene in grayscale first. The play floor and route network carry the most important large-area value separation; passengers, service fixtures, gates and selected overlays sit above them as compact, readable forms. Background water, far banks, roof mass and decorative trim receive lower contrast and fewer high-saturation surfaces than operational elements.

Keep most architecture low-to-moderate in saturation. Concentrate saturated cyan and amber in small functional marks, route edges, fixture faces and practical sources. Spirit Highlight is the rare accent, not a second base color. Use dark outlines, shape changes and patterns where two neighboring surfaces have similar luminance. Avoid thin color-only line work that disappears at the default camera distance or under color-vision filters.

Check contrast in the actual rendered composition, including UI over the 3D scene, rather than judging isolated swatches. As a provisional screening guide, target at least 3:1 luminance contrast for essential non-text state marks against adjacent surfaces and 4.5:1 for normal-size UI text; larger text and controls must still remain clearly separable. These are provisional design checks, not a claim of conformance. Confirm final measurements, font sizes and display behavior in-engine at 1280×720 and 1920×1080. Preserve readability after desaturation, grayscale conversion, protanopia, deuteranopia, tritanopia and high-contrast UI settings.

## Lighting and atmosphere

The base scene is an evening harbor with a cool, broad ambient fill from the river/sky and discrete warm lantern pools on occupied service edges, signs, piers and mooring points. Lantern Amber belongs to visible practical emitters; it should illuminate nearby surfaces and give stone facets warm/cool variation instead of painting the whole hall orange. Spectral Cyan is a reflected/wayfinding accent from the river and authored guidance elements, not a second global fill. Keep the floor, passenger silhouettes, access lane and gate mouths legible inside and between warm pools.

Use a stable key/fill relationship so state, forecast and camera do not alter authored geometry readability. Preserve contact shadows under fixtures and passengers while keeping route markings visible. Do not use black crush, hard theatrical spotlights, deep pools that conceal queues, dramatic backlight that erases silhouettes, depth of field, camera shake, or horror-style flicker. Fog may soften the distant river and background structures, but it must not veil any playable cell, route, passenger, fixture, gate, label or route overlay at any legal zoom.

### Time, distance and weather variants

- **Base evening:** cool river/sky fill, still water highlights and practical amber lanterns. Use this as the palette reference for normal terminal play.
- **Late night:** lower background luminance and quieter far-bank detail, with a modest increase in local lantern readability. Keep the floor and all gameplay overlays at the same functional clarity as the base evening; night is not a low-visibility challenge.
- **Pale afterlife daylight or dawn:** use a desaturated cool sky/river fill and softer shadows. Retain the same amber practical sources and map/state colors so players do not relearn the interface.
- **Rain at Driftwood Quay:** use damp, low-gloss stone planes, subdued river reflections and slightly cooler sky fill. Rain/wind may affect authored exposed-cell visuals only as specified by world/gameplay data. Never imply slippery movement, random hazards or changed timing beyond those rules.
- **Distance:** lower contrast, detail and reflection strength toward the far bank and horizon. Keep terminal edges, floor perimeter and gate approaches clear; atmospheric falloff is decorative and must not hide a playable boundary.

Weather changes must not alter operational colors, values or state patterns. Rain streaks, mist, moving water and particle effects remain low-density and avoid covering paths or text. The same accessibility and route cues remain present across all variants.

### Emission and bloom

Use emissive material only for small authored signs, signal lamps, limited route indicators and brief feedback attached to a real event. Keep emission shapes compact and their borders crisp. Bloom is optional and, if enabled, restrained so the original mark remains more legible than its halo. Do not add a scene-wide glow layer, glowing floor-grid, luminous passenger outlines at all times, procedural particles across the hall, or persistent animated route pulses.

The highest emission is reserved for an authoritative committed milestone or result, then returns to the normal state palette. Ordinary service feedback is local and brief; warnings rely on icon/text/pattern as well as color. No glow, pulse or lantern change may imply an income event, boarding, stock transfer, policy change or result that did not occur. Reduced Motion replaces nonessential movement with a stable icon/shape change and retains every operational cue.

## Scale and network growth

The local terminal remains the dominant view at all expansion stages. At 12×8, establish a clear dock-to-gate read and a visible perimeter identity. At 14×8 and 16×8, extend the east side with repeated functional quay/deck modules, wall/iron rhythm and one visible build-slot pair per authored stage. Keep the same camera, grid scale, route contrast and playable-floor value. Do not shrink passengers, fixtures, UI, or route marks to make expansion fit; bounded pan/zoom is for inspection and the default frame should show the full current footprint and every gate.

On the separate network map, grow from one to five distinct terminal silhouettes connected by clear route strokes. A committed cycle may briefly carry a single light along the authored route, but persistent labels, Focus/Automated/Standby emblems, demand, reputation, resource balances, bottlenecks and cycle outcome remain textual or symbolic. Network scale is authored terminal growth, not a city-builder sprawl.

## Direction checks

### Positive examples

- Faceted Weathered Stone quay blocks against nearly black river water, with a readable pale route band and a few Amber lantern pools.
- A Gothic iron gate frame whose silhouette and `Gate A` label remain clear whether its cyan selection outline is enabled or the image is grayscale.
- A small Spirit Highlight edge on the selected party, with a person-count badge and access icon that explain the selection without color.
- A rain variant that darkens distant water and adds restrained wet reflections while preserving the contrast of every walkable cell and route overlay.
- A Charter result that uses one concise committed-result seal and a brief, localized luminous accent, then leaves a persistent labeled five-terminal summary.

### Negative examples

- A warm, cozy reception hall with a central check-in desk, domestic lighting and hospitality décor that replaces the river crossing and Gothic maritime silhouette.
- A conventional mobile-management scene built from rounded toy buildings, candy-colored upgrade tiers, floating coin bursts and generic green/red status markers.
- A plastic miniature diorama with smooth, shiny, uniformly scaled pieces, beveled toy edges and a fake tabletop; low-poly facets should read as authored stone/iron geometry, not plastic collectibles.
- Photorealistic stone scans, realistic water simulation, photographic fog, skin detail or physically captured grime that fights the stylized angular world.
- A horror treatment using gore, corpses, skeletal staff, threatening silhouettes, oppressive darkness or jump-scare lighting. The afterlife remains calm and mysterious.
- A saturated cyan outline on every object, amber glow across the whole floor, heavy bloom, pulsing route carpet, dense fog, flickering lights or particles that obscure passenger groups.
- Green means valid and red means invalid with no icon, label, pattern, cost or reason; a success sound or screen flash with no persistent report; different automation policies indicated only by changing hue.
- Expansion communicated only by decorative roof growth, with no eastward cells or functional fixture/build-slot pair.

## Acceptance checks

Review a graybox and a representative material-lit terminal at the actual fixed camera. Evaluate the 12×8, 14×8 and 16×8 forms, then repeat at the complete-floor default zoom and inspection zoom. The color direction passes only when every applicable check below is observable; concept approval alone is not runtime or player validation.

| Check | Pass condition | Evidence to retain |
|---|---|---|
| Setting and tone | The river crossing, ferry harbor and Gothic maritime silhouette read immediately; the scene is mysterious and humane without resembling horror, a cozy reception hall or a mobile-management toy scene. | Camera-matched terminal views and a written art review. |
| Palette fidelity | The seven named starting colors and exact hex values in this document appear unchanged in the palette reference. Material response is judged under the project lighting, not by raw hex alone. | Palette/material swatch sheet and scene capture. |
| Board and silhouettes | At default camera/zoom, the complete playable floor, all gates, route, service fixtures and passenger groups remain separable at all three legal footprints. Roof, fog, pools, reflection and decoration hide no operative element. | Captures for each footprint, including a busy representative layout. |
| Functional color roles | Every tabled role has a consistent surface or UI use, a redundant icon/label/shape/pattern, and no contradictory use elsewhere in the scene. | Annotated role inventory and in-context UI/scene captures. |
| Value and contrast | Grayscale and color-vision preset reviews preserve floor edges, party groups, route/access markings, gate identity, warnings, selections and focus. Provisional luminance screening values are checked in-engine and any exception is documented. | Grayscale, preset and contrast review for representative scenes. |
| Lighting variants | Evening, night, pale daylight/dawn and Driftwood rain retain readable floor, parties, paths, fixtures, gate mouths and labels; weather does not imply unapproved mechanics. Fog remains background-only. | Matched captures with identical layout and camera. |
| Feedback authority | Emission/bloom is compact; the strongest emission appears only for an authoritative committed state/milestone. A forecast or ambient effect cannot be mistaken for boarding, payment, stock transfer or completion. | State-transition capture or short review recording plus persistent UI check. |
| Motion and accessibility | Reduced Motion preserves the state cue without nonessential motion; no operational meaning is audio-only or color-only; high contrast and monochrome remain understandable. | Accessibility preset review at normal and reduced-motion settings. |
| Growth and map | Eastward stages visibly add the authored cells and functional slot pair without implying free throughput. The route map identifies all terminal and policy states without relying on color or animated traversal. | Side-by-side footprint and network-map captures. |
| Technical fit | Validate transparent materials, reflection, emission and bloom cost in the target URP scene. Compare the active terminal against the provisional triangle, draw-call and texture budgets in the [performance specification](../11_Technical_Architecture/PERFORMANCE_SPECIFICATION.md); do not report a pass until measured on named hardware. | Unity scene, profiler capture and budget report when available. |

## Implementation proposals (provisional)

These are rendering proposals for a future target-scene review, not approved numerical settings or measured results:

- Prefer a compact URP setup with one broad cool ambient contribution, one stable directional key and a small number of baked or bounded practical lantern sources. If point lights become expensive, use carefully authored emissive fixtures with restrained baked/lightmapped influence.
- Prefer opaque stone, iron, painted timber and ferry materials. Use translucent river/mist layers only where they do not obscure the floor; verify sorting, overdraw and contrast in the target camera.
- Use authored low-poly facets and controlled roughness rather than high-frequency textures or physically realistic water. Use a simple distant water surface and restrained reflection accents.
- Keep fog distance and density settings outside the playable footprint and test the farthest visible terminal edge at each legal zoom. Disable or reduce bloom under reduced-motion/high-contrast options if the halo lowers readability.
- Profile actual shadow distance/resolution, transparent overdraw, emissive materials, reflection cost, visible draw calls and texture residency in a representative full terminal. The project's current performance budgets are provisional; tune from measured target hardware rather than copying hypothetical light counts or shader values.

No numerical photometric, exposure, fog, emission, bloom, shader, material-roughness, light-count or shadow-quality target is established here. Any numeric implementation value proposed later must be marked provisional and measured in the target Unity scene.

## Related authority

- [Master Game Design](../MASTER_GAME_DESIGN.md) — selected mechanics, camera, map stages and evidence status.
- [Project Status](../PROJECT_STATUS.md) — current design, runtime, player and production validation boundary.
- [Art Direction Bible](ART_DIRECTION_BIBLE.md) — selected style, visual contract, and shared readability rules.
- [World Design](../07_World_Design/WORLD_DESIGN.md) — terminal geometry, route and atmosphere behavior, authored weather and expansion.
- [UI/UX Design](../08_UI_UX/UI_UX_DESIGN.md) — color presets, high contrast, reduced motion, labels and operational readability.
- [Performance Specification](../11_Technical_Architecture/PERFORMANCE_SPECIFICATION.md) — provisional rendering budgets and required profiling evidence.
- [Visual Progression Specification](VISUAL_PROGRESSION_SPECIFICATION.md) — functional visual growth and network presentation.
- [Game Feel Specification](GAME_FEEL_SPECIFICATION.md) — authoritative feedback and motion limits.
