# Art Direction — Full Game Concept

**Status:** Creative direction is reopened for partner review. Six setting concepts and nine shortlisted progression studies exist, but no setting is user/partner-approved, production-locked, or runtime-validated. The author recommendation below is a hypothesis for discussion, not permission for mass production.

The functional asset list is in [Asset Requirements](../10_Asset_Requirements/ASSET_REQUIREMENTS.md); the partner-facing comparison is in [Game Presentation](https://tomashusivarga.github.io/last-stop-market-design/). See the [six setting candidates](CREATIVE_DIRECTION_CANDIDATES.md), [targeted visual/audio research](CREATIVE_DIRECTION_RESEARCH.md), [nine-stage progression spec](VISUAL_PROGRESSION_SPEC.md), [game-feel spec](GAME_FEEL_AND_FEEDBACK.md), and [first-slice brief](../17_Game_Presentation/FIRST_VERTICAL_SLICE.md).

## Recommendation for partner review

**Lead candidate: Resonant Biome.** Recommend taking the vivid, welcoming bio-architecture direction into the next creative review because it has the strongest ownable silhouette in the current concept set: three pale translucent seed-pod shells, a rigid indigo support frame, coral-lit manufactured service fixtures, and a familiar ferry network. It keeps counters, queues, gates, passengers and routes physically legible while giving the network a memorable world. Its modular proposal—three shell sizes, two rib families, repeatable mineral decks and rigid service modules—offers a manageable first prototype if translucency and organic detail stay restrained.

This is an author judgment from concept images and design mapping, not evidence that players prefer biopunk, that the style is unique in the market, or that its asset cost is acceptable. The research pass did not sample biopunk games specifically. The primary risks are generic alien-jungle shorthand, translucent overdraw, and decorative biology obscuring the board. Listening Garden remains the closest ferry-continuity alternative; Night Signal Cooperative is the clearest dispatch-signaling alternative. The independent first-image review shortlisted those three for progression exploration; a second review found the expanded packets still below threshold. The nine generated stage images do not validate player preference or production feasibility.

**Decision gate:** the user and development partner choose one candidate, request a revision, select another of the six, or reject all six. Until that choice, keep production assets and setting-specific Unity work parked. The [first audiovisual prototype brief](../17_Game_Presentation/FIRST_VERTICAL_SLICE.md) remains neutral and bounded.

## Independent review and evidence limits

Two image-only rubric passes found no hard fail, but no setting packet passed the 65-point advancement threshold. The first six single-image packets scored **47–53.5/100**. The second pass, which considered the nine generated progression scenes for the shortlist, scored Listening Garden **51**, Resonant Biome **53.5**, and Night Signal Cooperative **57**. These are structured reviewer judgments from instances of the same model family, not independent player research or objective quality measurements. The second pass judged Night Signal strongest on first-scene route/signaling clarity, while noting its aerial-tram fiction and night-emissive risks.

The generated stage scenes still do not visibly prove the exact 12×8→14×8→16×8 grid, the +16 legal cells and slot pair for each purchase, or the complete Charter schedule and result report. Use the existing data-authored [progression sheet](../17_Game_Presentation/outputs/gameplay/08_progression_sheet.svg), [Charter mockup](../17_Game_Presentation/outputs/gameplay/07_coastal_service_charter.svg), and the [Visual Progression Spec](VISUAL_PROGRESSION_SPEC.md) for those exact rules. Treat the generated scene images as environmental direction studies, never as exact fixture placement or runtime proof. The first candidate selection therefore remains a discussion recommendation only.

## Shared visual contract

- Use one fixed elevated three-quarter orthographic 2.5D camera and a separate flat network map. At default zoom show the complete playable floor and every gate; allow bounded pan and zoom only for inspection.
- Preserve the data-authored 12×8 footprint, purchased eastward stages at 14×8 and 16×8, fixture footprints, routes, access, passenger paths, service, inventory and gate states. Generated art is only a composition reference; author all coordinates, labels, UI and gameplay fixtures from data.
- Keep roofs cut away above the play area. Put landmarks at the perimeter or background so they cannot conceal paths, passengers, counters, queues, or state overlays.
- Encode route, access, policy, gate, focus, automated and standby state through shape, pattern and label as well as color. Maintain a continuous high-contrast step-free route in every layout.
- Avoid depth of field, heavy bloom, blur, camera shake, busy particles, foreground foliage and sustained screen pulses. Use brief, localized feedback only when an authoritative state transition occurs; every cue has a persistent UI equivalent.
- Do not imply free exploration, combat, player-owned/retimed vehicles, managed staff, passive/offline income, automatic stock purchasing, or passenger collision/blocking beyond the current design rules.
- Generate no readable text in concept art. Add names, maps, policy labels, numbers and exact interface in authored UI/vector assets.

## Lead-candidate visual identity: Resonant Biome

**Emotional target:** a calm, competent service network inside a living-looking but carefully designed habitat. The player is a steward of reliable public passage, not a scientist harvesting organisms. The station should feel quietly alive after useful work while its rules remain mechanical and understandable.

**Thumbnail read:** three smooth, pearl-mint seed-pod shells frame a compact mineral terminal; deep indigo root-shaped beams hold the roof; coral-pink channels outline rigid counters and gates; a clean gangway leads to a small bio-composite ferry. People stay familiar and unmodified. At default zoom, the hall silhouette and gate openings read before the biological detail.

**Material and color rules:** matte pearl/mineral floor; opaque or lightly translucent pod shells; deep indigo structural ribs; restrained mint in the shell; coral-pink used sparingly for manufactured fixture trim and selected state highlights; warm amber reserved for deadlines, confirmed operations and critical alerts. No gameplay meaning depends on hue. Prefer opaque geometry; translucency is a small, measured accent, not a full-screen layer.

**Shape and fixture rules:** service counters, ticket kiosks, parcel lockers, queue rails, ramps, gate frames, the Dispatch Board and Stock Runner remain unmistakably manufactured objects with regular geometry and stable footprints. Organic roots are repeating beams at the outer edge. No tendril crosses a cell or becomes a fake interactive fixture. East expansion adds repeatable mineral deck modules and pod supports rather than a unique organism per terminal.

**Living-world motion inventory:**

| Element | Trigger and movement | Boundary |
|---|---|---|
| Ferry and gangway | Arrive, moor, board, depart only on the authored timetable; a subtle gangway settle follows a real arrival. | No player vehicle control, route editing or added departure. Freeze with simulation pause. |
| Passenger groups | Shared walk, queue, use-service, wait, board and exit states follow authoritative path/service events. | Keep count and logical route state authoritative; pool at high load; passengers do not block cells. |
| Ticket/parcel fixtures | Kiosk or locker opens briefly on a completed service event; exact stock/sale updates appear in the ledger. | No opening on forecast or failed request; no additional inventory or income. |
| Stock transfer | A short, discrete chute/crate indication on the actual Stock Runner transfer event. | Represents owned stock transfer only; never automatic purchase, replenishment or hidden remote work. |
| Pod and channel environment | Very slow membrane shimmer or a restrained localized light response after a terminal/network milestone; idle water/air motion is low amplitude. | Ambient motion is cosmetic, non-repeating, reduced-motion compatible, and never resembles an operational decision or payout. Pause freezes simulation-bound response. |
| Routes and Charter | A brief route pulse follows a committed, real active-cycle event; after the fifth Charter slot, a single light travels across the five connected map nodes. | No pulse during closed-game time, no new reward, and no fabricated result; show text/report and accessibility state. |

Limit the first reusable kit to three rigid pod-shell sizes, two rib families, modular indigo supports, deck/floor tiles, manufactured counters, queue rails, a kiosk, parcel bank, gate frames, map nodes and small background clusters. Avoid procedural growth, creatures, volumetric pollen, moving crowds outside simulation entities, unique per-cell plants and screen-wide emissive overdraw. The candidate progression transformations and functional limits are specified in [Visual Progression](VISUAL_PROGRESSION_SPEC.md); event timing, priority, sound and reduced-stimulation behavior are in [Game Feel](GAME_FEEL_AND_FEEDBACK.md) and [Audio Design](AUDIO_DESIGN.md).

## Six-setting exploration and prior baseline

The comparison and complete fiction-to-mechanic mappings are in [Creative Direction Candidates](CREATIVE_DIRECTION_CANDIDATES.md). The six first-pass images and nine progression studies are listed below. All six first-pass scenes use the same intended early operation, and the shortlisted three have an early, midgame, and Charter image. They are generated art concepts: their geometry, camera and fixture placement are approximate, not exact playable layouts. Read the [research note](CREATIVE_DIRECTION_RESEARCH.md) as design inspiration, not market validation.

| Setting | Initial comparison image | Early | Midgame | Charter |
|---|---|---|---|---|
| Listening Garden | [Concept](../outputs/creative-direction/web/01-listening-garden.jpg) | [Early](../outputs/creative-direction/web/progression-listening-garden-early.jpg) | [Midgame](../outputs/creative-direction/web/progression-listening-garden-mid.jpg) | [Charter](../outputs/creative-direction/web/progression-listening-garden-charter.jpg) |
| Folded Archive | [Concept](../outputs/creative-direction/web/02-folded-archive.jpg) | — | — | — |
| Night Signal Cooperative | [Concept](../outputs/creative-direction/web/03-night-signal-cooperative.jpg) | [Early](../outputs/creative-direction/web/progression-night-signal-early.jpg) | [Midgame](../outputs/creative-direction/web/progression-night-signal-mid.jpg) | [Charter](../outputs/creative-direction/web/progression-night-signal-charter.jpg) |
| Cloudline Relay | [Concept](../outputs/creative-direction/web/04-cloudline-relay.jpg) | — | — | — |
| Glasshouse Districts | [Concept](../outputs/creative-direction/web/05-glasshouse-districts.jpg) | — | — | — |
| Resonant Biome | [Concept](../outputs/creative-direction/web/06-resonant-biome.jpg) | [Early](../outputs/creative-direction/web/progression-resonant-biome-early.jpg) | [Midgame](../outputs/creative-direction/web/progression-resonant-biome-mid.jpg) | [Charter](../outputs/creative-direction/web/progression-resonant-biome-charter.jpg) |

The sections below preserve the previous harbor treatment as a reference for existing assets and mechanics. They are a **legacy comparator**, not a chosen art direction. Do not copy its coastal palette or terminal architecture into production unless the user and partner select that setting.

## Previous harbor comparator: visual identity (not approved)

The previous proposal presented tactile coastal ferry terminals growing into a dependable island network. It used a handcrafted low-poly 2.5D diorama style, simplified geometry, painted timber and stone, soft coastal lighting, and selective detail around working services. Keep this paragraph as a comparison record only.

The art direction supports two simultaneous readings:

1. At a glance, the player sees the terminal’s shape, gates, departure flow, and operational scale.
2. At close zoom, the player recognizes the specific service fixture, passenger group, automation state, or upgrade that changed the operation.

The handcrafted treatment was a provisional creative direction at that time; it is no longer the active creative decision.

## Earlier harbor treatments (legacy comparison)

The four earlier study images compared a clay miniature, graphic isometric, low-poly, and the previous handcrafted terminal treatment. They are legacy concept references, not current candidates, player preference evidence or production feasibility evidence.

| Treatment | Strength | Trade-off for this game |
|---|---|---|
| Clay miniature | Tactile, personable surfaces give the harbor a distinctive handmade character. | Soft edges and material texture can blur queue rails, cell boundaries, and small service fixtures at the default camera. |
| Graphic isometric | Clean silhouettes and simplified color blocks make the board easy to parse. | Its flatter, diagram-like look gives less of the inhabited coastal place and upgrade transformation the game needs to communicate. |
| Low-poly | Simplified geometry is compatible with a modular kit and keeps functional forms legible. | A generic low-poly treatment risks losing the warm, crafted identity if used without stronger material and lighting direction. |
| Handcrafted 2.5D diorama (previous provisional choice) | Combines readable low-poly shapes with painted timber, stone, soft coastal light, and miniature scale; it can show a welcoming place while keeping operational fixtures distinct. | More material, lighting, and set-dressing work than a flat graphic treatment; detail can compete with route feedback if allowed onto the playable floor. |

The handcrafted terminal treatment was the provisional design judgment at the time of this earlier comparison. It is not the current recommendation, evidence that players prefer that style, or proof that the art pipeline meets cost or performance targets. Its route-readability observations remain useful shared constraints; its setting-specific kit, palette and architecture remain optional.

## Camera and composition

- Use one elevated three-quarter orthographic camera for all terminal play. Keep yaw and tilt fixed so route distances, footprints, and upgrade changes remain comparable between terminals.
- Allow bounded pan and zoom. At the default view, the whole active floor and every gate are visible; close zoom supports inspecting a queue or fixture without hiding the next departure.
- Use a separate flat coastal map for campaign/network navigation. Do not mix the network map and terminal camera.
- Keep roofs cut away or selectively hidden over the operational floor. Important counters, passenger heads, attendants, queue markers, and path overlays must not be hidden by foreground architecture.
- Avoid depth of field, heavy bloom, motion blur, camera shake, or fast zooms that obscure the plan.

## Previous harbor palette and shape language (legacy comparator)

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

## Previous harbor progression treatment (legacy comparator)

Progression must change the player’s capabilities, not only the dressing. Use the same camera and presentation scale in the comparison sheet, and show each newly available module, route, or service in use.

| Stage | Playable change | Visible transformation |
|---|---|---|
| Tinbell Pier | First network node; one gate, one short crossing, and the basic ticket shift | 12×8 hall with one counter, one queue, one gate; map shows one active node |
| Slate Steps | Second node and route; access and transfer services become part of the layout decision | Same 12×8 footprint with cliffside landing, visible ramp/handrail, information point, and a queue-policy marker |
| Gull Market | Third node and route; market/parcel stock and service-throughput choices; parcel locker unlocks at 12 TR | Same 12×8 footprint with market counter, warehouse/par-transfer rack, parcel locker, ticket kiosk, and Stock Runner status |
| Driftwood Quay | Fourth node and route; forecast weather, cover investment, and overlapping departures increase routing choices | Same 12×8 footprint with exposed cells visibly marked for rain delay, continuous covered walkway, shelter, and two timed queues |
| Lantern Harbor | Fifth node and route; Gate B and Dispatch Board at 22 TR combine learned systems | Same 12×8 footprint with two clearly numbered gates, Dispatch Board, five-node map and dense but separable queue flows |

The progression sheet must show the network map growing from one to five connected nodes. Each terminal begins with its authored 12×8 board; two functional east-wing stages can extend any eligible terminal to 14×8 and then 16×8, adding build slots without implying hidden throughput. Annotate each added route, gate, service, automation rule, expansion and the new player responsibility. Denser, overlapping operation and functional fixture modules can show scale, while the two added rows of cells must remain legible. Show Queue Marshal policy states, Stock Runner's warehouse-to-terminal par transfer, the Dispatch Board's gate assignment and order counter, Gate B, and weather/cover differences as readable functional states. The five-cycle Coastal Service Charter runs every terminal at each slot, rotates one Focus through all five, and requires four Automated remotes with no Standby; the map and report show its fixed profile schedule, persistent layouts/stock/upgrades, per-terminal contribution and people-pooled score. Regional Signal Network appears after `LANTERN_06` and 40 TR as an optional coverage forecast for upcoming Charter stock requests, not an earlier terminal upgrade or automatic reallocation. Roof plants, lights, signage, and accumulated props can enrich each scene, but cannot be the primary evidence of progression.

## Previous harbor lighting, materials, and motion (legacy comparator)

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
