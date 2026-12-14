# Art Direction — Full Game Concept

**Status:** Production-facing concept specification; no assets, engine rendering, or performance targets have been validated.

The functional asset list is in [Asset Requirements](../10_Asset_Requirements/ASSET_REQUIREMENTS.md); the partner-facing art comparison is in [Game Presentation](https://tomashusivarga.github.io/last-stop-market-design/).

## Visual identity

Present the game as a set of tactile coastal ferry terminals that grow into a dependable island network. Use a handcrafted low-poly 2.5D diorama style: simplified geometry, readable silhouettes, painted timber and stone, soft coastal lighting, and selective small details around working services. The scene should feel welcoming and inhabited without turning the operational floor into a decorative miniature.

The art direction supports two simultaneous readings:

1. At a glance, the player sees the terminal’s shape, gates, departure flow, and operational scale.
2. At close zoom, the player recognizes the specific service fixture, passenger group, automation state, or upgrade that changed the operation.

The chosen treatment is a provisional creative direction, not a validated production lock.

## Compared visual treatments

The four existing study images compare a clay miniature, graphic isometric, low-poly, and the recommended handcrafted terminal treatment. These are concept references, not player preference or production feasibility evidence.

| Treatment | Strength | Trade-off for this game |
|---|---|---|
| Clay miniature | Tactile, personable surfaces give the harbor a distinctive handmade character. | Soft edges and material texture can blur queue rails, cell boundaries, and small service fixtures at the default camera. |
| Graphic isometric | Clean silhouettes and simplified color blocks make the board easy to parse. | Its flatter, diagram-like look gives less of the inhabited coastal place and upgrade transformation the game needs to communicate. |
| Low-poly | Simplified geometry is compatible with a modular kit and keeps functional forms legible. | A generic low-poly treatment risks losing the warm, crafted identity if used without stronger material and lighting direction. |
| Handcrafted 2.5D diorama (selected) | Combines readable low-poly shapes with painted timber, stone, soft coastal light, and miniature scale; it can show a welcoming place while keeping operational fixtures distinct. | More material, lighting, and set-dressing work than a flat graphic treatment; detail can compete with route feedback if allowed onto the playable floor. |

This selection is a provisional design judgment: it best balances gameplay readability, a recognizable coastal identity, and a plausible shared-kit production approach. It is not evidence that players prefer the style or that the art pipeline has met cost or performance targets. Keep the floor, route overlays, queues, and fixture silhouettes visually simple; concentrate handcrafted detail on modular walls, roofs, signs, and a small set of reusable props. Reuse the same 12×8 kit, camera, materials, and terminal-specific structural modules, with restrained variants rather than bespoke scene dressing. This limits asset scope while protecting route contrast and close-zoom recognition.

## Camera and composition

- Use one elevated three-quarter orthographic camera for all terminal play. Keep yaw and tilt fixed so route distances, footprints, and upgrade changes remain comparable between terminals.
- Allow bounded pan and zoom. At the default view, the whole active floor and every gate are visible; close zoom supports inspecting a queue or fixture without hiding the next departure.
- Use a separate flat coastal map for campaign/network navigation. Do not mix the network map and terminal camera.
- Keep roofs cut away or selectively hidden over the operational floor. Important counters, passenger heads, attendants, queue markers, and path overlays must not be hidden by foreground architecture.
- Avoid depth of field, heavy bloom, motion blur, camera shake, or fast zooms that obscure the plan.

## Palette and shape language

Use deep sea teal and navy for structural framing, pale stone and chalk for floors, warm wood for counters, and lantern amber for active services. Give each terminal one secondary identity accent while retaining the shared palette:

| Terminal | Secondary accent | Spatial identity |
|---|---|---|
| Tinbell Pier | Sea-glass green | Compact timber waiting hall and a single visible gate |
| Slate Steps | Blue-grey | Stepped cliffside approach paired with an obvious ramp and landing |
| Gull Market | Ochre | Market wing, parcel service, and distinct stock storage |
| Driftwood Quay | Storm blue and rust | Exposed dock edge, covered walkway, and weather-protection modules |
| Lantern Harbor | Warm gold | Large network hub with multiple numbered gates and a central dispatch board |

Color is an accent, not the only signal. Gates have number/letter shapes, services use distinct silhouettes and icons, and routes use line style and direction markers.

## Functional silhouettes

Give each actionable object a recognisable profile at default zoom:

- Ticket service: broad front counter with a clear service opening.
- Self-service ticketing: narrow freestanding kiosk with a lit screen shape.
- Information service: upright signpost or map board.
- Market service: stocked counter with a canopy or shelf profile.
- Parcel pickup: locker bank with compartment rhythm.
- Shared warehouse: compact, clearly labeled stock stacks with three good silhouettes (Harbor Tea, Oat Cakes, Parcel parcels), capacity markings, and visible transfer destinations; the Stock Runner is a policy/state indicator and no animated worker is required.
- Queue rail: repeating barrier posts that visibly define waiting cells.
- Accessible route: continuous wide floor band, ramp, and rail; never stairs alone.
- Human attendants: optional background presence with a shared coastal uniform; they are visual dressing and have no assignment marker, payroll, or simulation state.
- Boarding gate: framed opening with a large distinct gate identifier.
- Ferry: a readable vessel silhouette that matches its authored timetable; vessels are not player-owned, assigned, or retimed.
- Queue Marshal: a fixed policy plaque beside the queue with three distinct, labeled states—Shortest Wait, Earliest Departure, and Step-Free First—and a visible current choice.
- Stock Runner: a warehouse-to-terminal transfer indicator showing each good's par level, available shared stock, and transferred amount; it never implies automatic purchasing.
- Dispatch Board: a readable departures-and-gates board with the selected assignment policy and manual-order counter. It auto-assigns eligible parties and supports player exceptions; no vessel controls are shown.
- Automation: visible ticket/parcel kiosks and the fixed policy/status fixtures above; do not depict a controllable worker routine.

Avoid decorations that resemble usable fixtures. Non-functional props should stay outside the grid or use subdued contrast.

## Functional progression across terminals

Progression must change the player’s capabilities, not only the dressing. Use the same camera and presentation scale in the comparison sheet, and show each newly available module, route, or service in use.

| Stage | Playable change | Visible transformation |
|---|---|---|
| Tinbell Pier | First network node; one gate, one short crossing, and the basic ticket shift | 12×8 hall with one counter, one queue, one gate; map shows one active node |
| Slate Steps | Second node and route; access and transfer services become part of the layout decision | Same 12×8 footprint with cliffside landing, visible ramp/handrail, information point, and a queue-policy marker |
| Gull Market | Third node and route; market/parcel stock and service-throughput choices; parcel locker unlocks at 12 TR | Same 12×8 footprint with market counter, warehouse/par-transfer rack, parcel locker, ticket kiosk, and Stock Runner status |
| Driftwood Quay | Fourth node and route; forecast weather, cover investment, and overlapping departures increase routing choices | Same 12×8 footprint with exposed cells visibly marked for rain delay, continuous covered walkway, shelter, and two timed queues |
| Lantern Harbor | Fifth node and route; Gate B and Dispatch Board at 22 TR combine learned systems | Same 12×8 footprint with two clearly numbered gates, Dispatch Board, five-node map and dense but separable queue flows |

The progression sheet must show the network map growing from one to five connected nodes. Each terminal begins with its authored 12×8 board; two functional east-wing stages can extend any eligible terminal to 14×8 and then 16×8, adding build slots without implying hidden throughput. Annotate each added route, gate, service, automation rule, expansion and the new player responsibility. Denser, overlapping operation and functional fixture modules can show scale, while the two added rows of cells must remain legible. Show Queue Marshal policy states, Stock Runner's warehouse-to-terminal par transfer, the Dispatch Board's gate assignment and order counter, Gate B, and weather/cover differences as readable functional states. The five-cycle Coastal Service Charter runs every terminal at each slot, rotates one Focus through all five, and requires four Automated remotes with no Standby; the map and report show its fixed profile schedule, persistent layouts/stock/upgrades, per-terminal contribution and people-pooled score. Regional Signal Network appears after `LANTERN_06` and 40 TR as an optional coverage forecast for upcoming Charter stock requests, not an earlier terminal upgrade or automatic reallocation. Roof plants, lights, signage, and accumulated props can enrich each scene, but cannot be the primary evidence of progression.

## Lighting, materials, and motion

- Use broad, soft daylight with local warm lamps. Maintain enough floor contrast for route lines and floor cells to remain legible.
- Use matte or lightly rough materials. Reserve bright, high-contrast emission for active service state, deadlines, alerts, and confirmed upgrades.
- Give passengers a small shared animation set: walk, queue, use service, wait, board, and exit. Keep idle animation subtle and avoid crowd motion that masks lane boundaries.
- Human attendants, if shown, use idle or simple ambient service loops as visual dressing. Their animation does not control throughput, routing, stock, or dispatch.
- Ferry motion is limited to the authored timetable: arrive, moor, load, and depart. Keep vessels mostly outside the hall view so they do not dominate the operational layout.
- Use short effects for placement confirmation, service completion, dispatch, upgrade installation, and milestone unlocks. Pair each effect with the interface state change.

## Consistency rules

- Reuse a shared modular terminal kit: floor tiles, wall/roof modules, beams, doors, railings, lights, service fronts, and signs.
- Terminal-specific architecture comes from a small set of distinctive structural modules, not a completely separate art style for every stage.
- Passenger silhouettes, optional attendant uniforms, service icons, gate numbering, route lines, and UI badges use one design language throughout the campaign.
- Do not render text into generated images. Add readable signs and interface labels using authored vector or game UI assets.
- Align all gameplay mockups to the same camera, grid scale, fixture footprints, HUD proportions, and terminal geometry.

## Production and evidence limits

The existing four image treatments are mood comparisons only. Their scene details and fixture positions are not authoritative game data. For production exploration, use hosted image generation only for concept composition and background references; all spatially exact layouts, route states, labels, and interfaces must be authored from the design data.

Generated concepts are not approved production assets. Verify rights applicable to the service, then model or paint final assets, import them into the actual Unity project, and inspect scale, materials, lighting, animation, route readability, and performance before approval.
