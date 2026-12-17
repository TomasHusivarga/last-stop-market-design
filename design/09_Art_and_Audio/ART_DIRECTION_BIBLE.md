# Spectral River Harbor — Art Direction Bible

**Authority:** Approved creative direction for Last Stop Market. This document governs visual style and presentation; it does not authorize changes to gameplay rules. **Production status:** art direction selected; no generated image or asset is thereby approved for production, and no Unity runtime has been visually validated.

## Five shores · D-054

The [shore table](../07_World_Design/WORLD_DESIGN.md#five-shores-and-crossing-rules) governs local architecture, landscape, ferries and local arrival body shapes. It supersedes earlier requirements for Gothic shapes or a single palette at every terminal. Keep the approved finish, visual hierarchy, shared river, spirits and accessible signal language. Treat the older kit as a construction reference. Keep every shore premodern. At thumbnail size, test whether the coast, sinkhole, delta, fjord and maple inlet can be distinguished with color removed.

## Evidence and how to use this bible

The private owner-supplied production reference sheet is the primary target for asset-level shape, color relationship, surface and atmosphere. Consult the [visual reference index](Visual_References/VISUAL_REFERENCE_INDEX.md) for current source provenance and extracted principles. Historical architecture is construction inspiration; game screenshots are technique and readability references. Neither is permission to copy protected designs or imagery.

The owner-approved three-preview concept set locks the shared atmosphere, palette, silhouette language and network-scale progression described here. The river-wide key art establishes the harbor and regional mood; the close terminal study establishes the terminal, spirits and ferry; the five-site network finale establishes the connected network's larger-scale culmination. These are approved visual direction concepts for production reference, not runtime screenshots, exact gameplay layouts, UI evidence, production assets, or proof of performance or player response. The supplied production reference PNG remains the primary target for asset-level execution. Verify any resulting asset against its owning specification and inspect it in the target Unity project before acceptance.

**Verified constraints** in this bible are those stated by the current design package: one fixed elevated three-quarter orthographic 2.5D gameplay camera; the whole playable floor and every gate visible at default zoom; bounded pan/zoom for inspection; a separate flat network map; 12×8 initial terminal floor, eastward growth to 14×8 then 16×8, with each expansion adding 16 legal cells and one functional fixture-slot pair; simulation state is authoritative and presentation renders it. **Art-direction decisions** below are binding style rules. **Targets/proposals** such as hex colors, detail levels and rendering budgets are starting points to tune in the actual project, not measured runtime facts or immutable shader values.

## Identity and emotional register

Depict a small, reliable public crossing in a mysterious afterlife river network: premodern ferry infrastructure, spectral travelers and ferries, and a service that grows into a connected regional hub. The place is uncanny through scale, still water, distant ruins and luminous spirits, yet humane through shelter, clear wayfinding, patient service and warm points of welcome. Mystery must never become threat or horror.

The governing read is **high-fidelity, stylized, atmospheric 3D**. Build a tactile world from broad stone, timber and metal masses, with distinct local rooflines and controlled emissive accents. The setting should feel authored and inhabitable rather than photoreal, toy-like, corporate, or like a generic mobile management diorama.

## Shape language and silhouettes

- Favor strong, clean silhouettes assembled from simple planar masses. Choose local supports, rooflines, bridges and quay edges from the shore table. Repeat a small number of modular forms so each terminal feels built from a coherent kit.
- Place the largest vertical forms at the perimeter and in the distant skyline. Keep service counters, gate openings, queue paths, passenger groups and access lanes visible from the fixed camera. Remove or hide roofs over the active play floor.
- Give functional fixtures a manufactured, stable read: counters, registration shrines, parcel handling, queue rails, gates and information points have distinct footprints, access faces and clear tops. Ornament must not disguise which side is used or suggest a different interaction.
- Spirits use compact, original silhouettes: a simple wisp, a readable cloaked traveler, or a taller guide-like figure. Distinguish gameplay-relevant types with silhouette, posture, accessory or authored indicator, not hue alone. Avoid ordinary plastic miniature humans with a transparency effect pasted over them.
- Vessels read as rivercraft first: elongated hull, raised curved prow, visible deck and boarding edge, restrained canopy or cabin, and a few unmistakable lanterns. Small and advanced variants share a family profile; capacity is not communicated by decorative size alone.
- Enlarge or simplify details that vanish at default zoom. A small number of strong arches, lanterns and hull lines is preferable to many thin trims.

**Positive:** a blocky stone quay with a repeated pointed arcade; one amber lantern marks the registration counter; an uncluttered gangway leads to a narrow spectral ferry whose curved prow reads against dark water.

**Negative:** an unbroken cathedral wall hiding all fixtures; lace-like trim across every surface; branches or hanging signs crossing legal movement; an oversized vessel obscuring the terminal; many tiny props competing with travelers.

## Fidelity benchmark

**Sea of Thieves** is the owner's reference for AAA-quality stylized 3D craftsmanship. This replaces earlier requests for a low-poly finish. The harbor concepts still guide the mood, architecture and colors. Keep our own designs, spectral river and five distinct shores. Leave pirate imagery and the reference game's specific designs out of the brief.

Use Tinbell as the first check. At normal zoom, the player should immediately see where the ghosts arrive, wait and board. Keep the floor quiet and concentrate the richest detail around the entrance and ferry. At close zoom, look for evidence of how things are made and used.

- **Buildings** — Recess doors and windows into the walls. Let roof layers cast shadows and show where timber bears on stone.
- **Ferry** — Follow the hull with the planks. Show worn paint at the boarding edge, taut lines at the moorings and a different response to lantern light on brass and wet wood.
- **Ghosts** — Give each figure a recognizable silhouette. Let cloth hang from the shoulders and trail the body in motion. Keep the face readable through the glow.

Review the same scene in Unity at both distances and in motion. Keep crisp cuts, broad planes and flowing curves where they suit the material. Uniformly rounded edges, dense meshes and larger texture maps alone cannot establish fidelity.

## Geometry, construction and surface fidelity

Shape edges to suit the construction and how they catch the light. Keep silhouettes crisp; avoid noisy triangulation, accidental spikes, melted forms and dense micro-geometry. Use modular construction and consistent scale, pivots, connection points and surface orientation as defined in the [architectural kit specification](ARCHITECTURAL_KIT_SPECIFICATION.md). Model detail where it supports silhouette, material recognition, location identity or close inspection; do not model detail whose only effect is distant visual noise.

Surfaces should have hand-authored visual hierarchy without pretending to be photographic scans. Stone is broad, cool, worn and mostly matte; timber has a few directional plank and edge cues; bronze is aged and selective; spectral elements are smooth or softly faceted. Use restrained roughness variation and larger value/color patches. Texture detail must not produce high-frequency noise at the fixed camera. Avoid photoreal albedo, deep grime overlays, tiny repeated scratches, hard plastic sheen, and uniformly smooth toy surfaces.

Use shared materials and restrained texture sets where practical. The material and shader implementation, transparency strategy, budgets and acceptance checks belong to [Material and Shader Specification](MATERIAL_AND_SHADER_SPECIFICATION.md), not duplicated here. Treat any performance budget there as a proposal until profiled in Unity on target hardware.

## Palette and color roles

Preserve the reference sheet's contrast: deep navy and slate establish the mysterious river; weathered stone and timber keep the playable place grounded; cyan/teal identifies spectral presence; amber lantern light supplies human warmth and operational focus. The supplied values below are **color targets**, not immutable shader constants. Tune for contrast and accessibility in the scene.

| Target | Primary role |
|---|---|
| Deep underworld navy `#101C29` | Distant water, shadowed background and negative space |
| Dark blue slate `#233842` | Cool structural mass, roof and deep midground |
| Weathered stone `#52676E` | Quays, arches, floors and masonry |
| Spectral cyan `#23CFCB` | Spirits, restrained supernatural interaction accents |
| Spirit highlight `#95F8E8` | Small, brightest spirit edges or meaningful spectral event |
| Lantern amber `#EFAC50` | Warm practical lights, service welcome and selected confirmation |
| Aged bronze `#A86B3D` | Hardware, fittings and restrained trim |

Playable surfaces should separate in value from structural blockers. Keep most stone and timber non-emissive. Reserve the brightest cyan and amber for small, meaningful points. Warnings, invalid placement, automation, upgrade availability and success must also have distinct shapes, patterns, icons, labels or motion cues; no decision or state may depend on color alone. Exact state semantics and UI behavior are defined in the gameplay and UI specifications.

## Water, atmosphere, lighting and shadows

Water is a dark, readable plane with broad, low-amplitude reflections and localized spectral wake cues. Keep it visually subordinate to the terminal floor. Do not use mirror-like reflections, high-frequency sparkle or bright animated noise that competes with small entities. A ferry wake should clarify movement and arrival/departure, not create a persistent luminous route or imply unscheduled movement.

Layer atmosphere from clear foreground gameplay to softened distant architecture. Fog may separate the far river and skyline, but never veil playable cells, queue state, characters, gate mouths or route/access overlays. Avoid horror-style oppressive blackness, jump-scare lighting, excessive volumetrics and depth of field.

Use cool ambient fill to unify stone and water, with warm lantern pools to make service and shelter feel welcoming. Shadows should anchor objects and disclose form without blacking out useful surfaces. Keep contact shadows modest and stable. Bloom is subtle and limited to the brightest emissive accents; it must not wash out spirit edges, text, fixture boundaries or the grid. Avoid screen-wide glow, pulsing exposure and heavy post-processing.

## Composition and fixed-camera readability

The fixed camera and terminal bounds are design constraints, not style options. At default zoom, show the complete playable floor and every gate. Keep the operating floor unobstructed from the elevated three-quarter view; use perimeter landmarks, distant bridges, towers and ruins to create scale. The flat network map is a separate presentation mode, not a camera rotation of the terminal scene.

Prioritize readable layers in this order: floor and legal space; fixtures and access faces; passengers and queues; gates and vessel boarding relation; location landmark; distant atmosphere. Avoid foreground framing that masks cells, tall objects that cast broad visual clutter over play, and perspective tricks that distort footprint or grid adjacency. Do not bake coordinates, labels, UI, exact fixtures or game state into generated concept images; author those from data in the application.

Keep the 12×8 base and each eastward 14×8 and 16×8 expansion legible at consistent scale. Expansion should appear as a joined quay/deck extension with coherent supports and boundary treatment, while preserving visible functional space and step-free routes. Never imply more playable area or fixture slots than the authored layout provides.

## Motion, animation and effects

Animation is restrained, purposeful and subordinate to deterministic state. Simulation pause freezes simulation-bound motion and effects. Ambient environmental movement is slow, low amplitude, cosmetic, and should offer a reduced-motion path. Use short, localized cues on actual state transitions; pair transient effects with a persistent UI/report indication.

Spirits float or walk with simple reusable motion, readable waiting poses and clear service/boarding transitions. Avoid frantic bobbing, exaggerated squash, facial detail too small to read, or motion that implies collision or path occupancy. Ferries arrive, moor, board and depart only on authored schedule events; movement communicates those events without suggesting player vessel control. Wakes dissipate quickly. Construction and upgrade spectacle may reveal a foundation, light a lantern or add a modular form, but must not obscure the board or imply unmodeled gameplay.

Use particles sparingly: a few motes near a spirit, localized activation wisps, or a brief wake. Pool effects and control transparent overdraw as required by the technical specification. Never fill the screen with fog particles, sparks or repeating route pulses.

## Interface aesthetics

The interface belongs to the same maritime world through restrained slate surfaces, fine stone/bronze framing, clear architectural line motifs and limited cyan/amber accents. It remains a crisp management interface, not faux parchment, ornate fantasy HUD or decorative clutter. Preserve strong text contrast, stable alignment, concise labels and clear hierarchy. Use authored vector/UI graphics for all readable text, diagrams, maps, numbers and exact state. Functional clarity takes priority over in-world ornament.

Encode routes, access, focus, automated and standby states, warnings and placement validity through redundant non-color cues such as line pattern, symbol, outline, label and shape. Keep overlays distinguishable from underlying fixtures and playable floor. UI layout, input behavior and exact state presentation belong to the canonical UI/UX specification.

## Tone boundaries: positive and negative examples

| Use | Avoid |
|---|---|
| Quietly uncanny river, distant inhabited lights, welcoming shelter | Threatening darkness, gore, skull motifs, hostile apparitions, jump scares |
| Worn but cared-for masonry, repaired timber, purposeful lanterns | Ruin porn, filthy decay, abandoned-horror framing |
| Spirits with varied, gentle silhouettes and composed body language | Screaming faces, distorted anatomy, aggressive monsters |
| Small cyan and amber points with clear purpose | Every edge glowing, neon overload, bloom as a substitute for form |
| Distinct playable fixture silhouettes and open routes | Busy diorama clutter, hidden interaction faces, blocked sightlines |
| Purposeful shapes and material-specific detail | Photoreal scans, plastic toy sheen, noisy micro-detail |
| Calm event animation tied to actual simulation state | Continuous spectacle, fake traffic, misleading state pulses |

## Production and conflict rules

This bible fixes the selected Spectral River Harbor direction; there is no pending setting selection. Historical candidates, the former Resonant Biome recommendation, and prior generic coastal direction are superseded for current creative use. Keep their files only as historical records; do not treat them as authority for new assets.

This document defines visual language only. The [gameplay systems](../04_Gameplay_Systems/GAMEPLAY_SYSTEMS.md), master design, content data and specialized specifications own mechanics, IDs, numeric behavior, asset dimensions and implementation detail. If a visual proposal appears to require a mechanic change, preserve the current contract and raise the conflict for design resolution rather than silently changing behavior. If a specialized visual spec conflicts with the selected style here, reconcile the documents before production. Until reconciled, keep the asset unapproved.

The direction and its three visual concepts are owner-approved, but production is not approved: runtime appearance, player readability, performance, accessibility and final asset acceptance remain to be verified in the actual Unity project. See [project status](../PROJECT_STATUS.md) and the [asset acceptance workflow](https://github.com/TomasHusivarga/last-stop-market-design/blob/main/design/PUBLIC_RESEARCH_REFERENCES.md).
