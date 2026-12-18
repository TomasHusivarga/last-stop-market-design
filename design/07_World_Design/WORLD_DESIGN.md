# World Design — Spectral River Harbor

> **Current design · D-055** — Every shore feeds one central living current. The river receives the souls and sends them into their next lives. Keep local floor coordinates and expansion paths. [Real-time rules and test cases](../REALTIME_RIVER.md). Earlier shift, unlock and settlement rules below are historical.

## Previous design reference

**Design status:** Authored world and spatial specification. Spectral River Harbor is the active visual direction for this document; authored layouts and visual states are not runtime-validated scenes.

The [master design](../MASTER_GAME_DESIGN.md) owns the premise. This document owns world scale, terminal identity and spatial rules; [progression](../06_Progression_and_Content/PROGRESSION_AND_UNLOCKS.md) owns operation order and unlocks; [content_database.json](../06_Progression_and_Content/content_database.json) owns exact coordinates and layout data. Visual production follows the [Visual Progression Specification](../09_Art_and_Audio/VISUAL_PROGRESSION_SPECIFICATION.md), [Architectural Kit Specification](../09_Art_and_Audio/ARCHITECTURAL_KIT_SPECIFICATION.md), and [Color and Lighting Bible](../09_Art_and_Audio/COLOR_AND_LIGHTING_BIBLE.md).

## World premise and route

Last Stop Market follows five small ferry terminals along a spectral river in the afterlife. Spirits arrive, register, wait, and board on authored schedules. The player plans each hall, places service and automation fixtures, allocates shared stock, and gets people to scheduled departures. Any visible attendants are ambient background figures with no gameplay role.

The afterlife setting is conveyed through the dark river, distant spectral lights, distinct shore silhouettes and restrained lantern warmth. Operations and the changing route map carry the story: Tinbell reopens the first connection; Slate Steps joins school groups and commuters in one concourse; Gull Market adds parcels and market traffic; Driftwood Quay tests operations in coastal rain; Lantern Harbor completes the regional route. The player does not control a walking character or wander the settlements directly.

The authored campaign route remains Tinbell Pier → Slate Steps → Gull Market → Driftwood Quay → Lantern Harbor. A terminal opens after all six operations in the previous terminal are cleared. Operations have bounded authored schedules and one or two departures; Network Operations run all commissioned terminals on the same fixed 180-second cycle clock. Neither mode simulates an open-water world or pays for paused/closed time.

## Five shores and crossing rules

The five docks are arrival points for spirits entering the same afterlife. Each arch opens onto its own landscape. Newly arrived spirits echo that place, then catch a ferry onward across the river. We leave the far bank unseen. The operator looks after the crossing and never assigns anyone an afterlife.

| Arrival shore and terminal | Recognizable even without color | Local ghost and dock emblem |
|---|---|---|
| Bell Coast · Tinbell Pier | Greek-inspired crescent headland, ivory portico and tall cypresses | Flared glass body with a swinging drop · bell |
| Jade Hollow · Slate Steps | Maya-inspired limestone terraces around a forest pool and waterfall | Square head and floating stone terraces · three steps |
| Reed Delta · Gull Market | Egyptian-inspired sandbanks, reed beds and linen sails between twin pylons | Reed tips and three trailing streams · three reeds |
| Snow Fjord · Driftwood Quay | Norse-inspired dark timber spur beneath snowy peaks | Twin peaks over rolling mist · split peak |
| Maple Isles · Lantern Harbor | Japanese-inspired autumn inlet with two pavilions and an arched bridge | Swept curl and two flame tails · maple leaf |

Use the shore emblem on the entrance and local architecture. On the ticket, departure board and ferry use the scheduled time and actual gate. Two identical-looking ghosts can have different deadlines. Unlocking a dock opens another place to manage. Opening Gate B alone never adds a boat.

### A shift at Gull Market

In `GULL_05`, every arrival has the reeds and streaming tails of Gull Market. Commuters and transfer passengers share the 90-second sailing. The transfer group arrives ten seconds in and needs information before tickets. Day-trippers arrive at 55 seconds and parcel customers at 72. Both later groups have until 180 seconds.

Select the 90-second boat. A transfer party still needs information. Can a Priority Call get them through in time, or would another queue benefit more? After the shift, check whether moving the counter would have saved the order.

### What the simulation owns

- Resolve the model from the arrival terminal ID, including automated terminals and layout owners in challenges. Keep that model through service, rerouting and boarding. Retain the party ID, departure index, timetable and save format in every mode.
- Show the cutoff, actual gate and outstanding services. Only a boarding event confirms passage. Preserve mandatory services, intact families, FIFO order, capacity, access and existing miss rules.
- A missed departure stays a miss. Show the real delay. No reassignment, extra penalty, carryover or simulated arrival elsewhere.
- Missing art uses the neutral spirit and a QA warning. Missing bookings are content errors. Never derive eligibility from appearance. The earlier named outbound routes in FirstShift are legacy display data pending the gameplay owner’s UI migration.

### When to keep or revise this idea

At 1280×720 with color and motion removed, recognize each arrival shore from its crowd. In GULL_05 find the next boat and an at-risk party from the timetable alone. Switch gates and verify the model stays fixed. Repeat with neutral art and compare boardings, misses and settlement. Include an intact family and step-free route. Player testing remains open.

### Reading the whole dock

The entrance is on the near edge and the boarding gates are across the hall. A boat beside the entrance can make the journey look backwards. The gate is where a spirit checks through to the boat. On confirmed boarding, echo the same ticket shape at the gate and on the ferry, then show the party aboard. Keep the near-side arrivals visually separate. Do not send a party back through the waiting crowd or add a second timed walk. Validate the connection with the [whole dock review](../14_Quality_Assurance/QA_AND_TESTING_PLAN.md#whole-dock-review).

## Shared terminal geometry

Every terminal starts with a 12×8 grid of nominal 1.5-metre cells (18×12 metres). Network investment can add two east-wing stages, reaching 14×8 and then at most 16×8. Each stage adds exactly 16 legal cells and one functional fixture/build-slot pair. Preserve all earlier placements and routes. Added area creates build choice, not service throughput by itself.

| Terminal | Entrance | Authored gate cells | Fixed feature |
|---|---|---|---|
| Tinbell Pier (`tinbell`) | (5, 0) | Gate A (6, 7) | Straight starter hall |
| Slate Steps (`slate-steps`) | (5, 0) | Gate A (5, 7) | Structural piers at (5,3) and (5,4) divide sightlines |
| Gull Market (`gull-market`) | (5, 0) | Gate A (6, 7), Gate B (10, 7) | Parcel shelves at (3,3) and (8,3); Gate B inactive until installed |
| Driftwood Quay (`driftwood-quay`) | (5, 0) | Gate A (6, 7), Gate B (4, 7) | Exposed center crossing at x=4–6, y=2–6 |
| Lantern Harbor (`lantern-harbor`) | (5, 0) | Gate A (3, 7), Gate B (9, 7) | Piers at (5,3) and (6,3); Gate B inactive until installed |

Coordinates and gate IDs mirror the authored content data; do not approximate or move them for a landmark composition. The Second Boarding Gate unlocks at 14 TR and costs 180 CR. Its installation activates the pre-authored Gate B at Gull Market, Driftwood Quay or Lantern Harbor. Gate A remains sufficient to reach the 60% campaign clear; Gate B adds a meaningful assignment and route-space decision and can improve higher-grade performance.

### Cell and fixture rules

- Passenger routes use four-neighbour movement; diagonal steps are not allowed.
- Walkable, buildable, blocked and exposed state comes from the authored layout. Exposed cells can be walked through; coastal rain adds one 0.25-second tick per exposed cell and the repeatable weather-rush coastal squall adds two. Coastal Cover removes one tick on every exposed cell; covered walkway removes one additional tick only under its footprint. Clamp remaining delay at zero.
- Fixtures occupy authored footprints/orientations and must leave service access points and required routes reachable. Fixed piers, shelves, entrances and gate positions cannot be moved. Passengers follow grid paths to these destinations but never occupy or block navigation cells while moving, waiting, or being served.
- Covered walkway is a walkable overlay on exposed, buildable floor. It removes one weather-delay tick from the cells it covers; it does not block movement or create floor.
- Entrances, service access points and gates are distinct route destinations. Blocked parties never teleport; people do not create spatial congestion.
- Step-free paths and service reachability are checked after each committed placement and shown in preview using labels, shapes and route patterns as well as color.
- Service queues are logical FIFO lists, not passenger cells. Each provider has a finite number of admitted waiting-party positions, excluding the active job. Parties arriving when those positions are full remain visible in that provider's logical overflow with their original key `(queueArrivalTick, admissionSequence, partyId)` and patience deadline; overflow never occupies a grid cell or blocks an accessible route. When a position opens, admit the oldest overflow party before the next service-start decision. Service approach markers indicate destinations and overflow status only. Physical Queue Rails add two logical positions to one explicitly targeted adjacent provider; their 1×2 fixture footprint competes for build space and must preserve required routes.
- Free play uses bounded seeded passenger schedules on validated authored layouts, not generated campaign maps.

Nominal movement is one cell per four simulation ticks, or one simulated second per cell. Weather adds the profile's authored ticks per exposed cell before Coastal Cover and walkway reductions. These timing targets are provisional and must be checked against the authored schedules.

## Five location identities

### Tinbell Pier — First Bell

A compact quay marked by the First Bell, an open limestone bell portico and a single amber beacon over the river. Its calm spectral water and open sightlines make route length, queue state and the one active gate easy to compare. Weathered timber, slate piers and an uncomplicated ticket shelter establish the shared modular kit. Queue rails, a separate ticket kiosk and stock staging visibly change operations. Tinbell teaches ticket flow, step-free routing, optional concessions, transfer order and the first rain forecast.

### Slate Steps — Echo Stair

The Echo Stair is a stepped river landing beneath a stone concourse, with pale spectral reflections kept beyond the playable floor. Two fixed structural piers divide the hall's sightlines; a broad central aisle and continuous step-free ramp remain obvious at all zoom levels. Cool slate, amber wayfinding and bright service identifiers separate ticket and information flows. Operations introduce the Queue Marshal's deterministic policy choices and dispatch orders: Reroute and Priority Call.

### Gull Market — Lantern Exchange

A chain of amber quay lamps reflects beside the parcel landing, forming the Lantern Exchange landmark. The hall adds a market aisle, two fixed parcel shelves and marked stock staging under linen awnings. Painted dock numbers, restrained awnings and parcel cubbies identify service roles without cluttering routes. `GULL_01` unlocks Parcel Pickup requests at campaign wave index 13; the Parcel Locker unlocks at 12 TR for automatic parcel service. Finite stock, optional sales, parallel market service and two departures compete for floor space. Gate B exists in the authored layout but only becomes active when the player installs the second-gate fixture.

### Driftwood Quay — Veil Crossing

The Veil Crossing is an exposed boardwalk between dark river and distant spectral haze. Wind flags, storm glazing, warm route beacons and quiet exposed-cell markings make authored weather conditions legible. Two vertical segments on the west lane remove five exposed-cell delay ticks per party while preserving the authored two-cell step-free route; the cover is a walkable overlay. Coastal Cover reduces rain delay on every exposed cell and combines with local walkway coverage on the weather-rush squall. Its 280 CR total and six-cell footprint compete with other fixture investments and build space. Wet-floor decoration has no effect outside the authored rule, and no random gust or hidden slipperiness affects passengers. Gate B is laid out but inactive until installed.

### Lantern Harbor — Last Beacon

The Last Beacon is a tall split lantern tower beyond the playable terminal, a visible endpoint on the route map. The hall keeps the same 12×8 base board, but its two separated gate approaches, split departure boards and converging passenger needs create its capstone identity. Gate A and Gate B have different shapes and labels; passengers and UI show departure and gate explicitly. Gate B is present but inactive until purchased and installed. Without it, both departures can use Gate A and meet the 60% clear; with it, players can split feasible assignments and pursue higher medals. The final act combines known systems rather than adding a last-minute mechanic.

## Camera and interaction

- Use one fixed elevated three-quarter 2.5D camera; never rotate it. The default view frames the full current terminal footprint, from 12×8 through 16×8. Zoom ranges from 0.75× to 1.50×, and panning is clamped to the hall bounds plus a half-cell margin. Perimeter landmarks may frame the scene but may not hide the full playable board or any gate.
- The player selects fixtures from a compact tool tray, drags them onto the grid to preview placement, rotates supported modules in 90-degree steps, and confirms or cancels before committing. Selecting and interacting with fixtures or parties uses direct pointer or focused-grid input; interaction distance is not applicable because there is no player avatar.
- Selecting a passenger group highlights its service sequence, current queue, departure, gate and access needs.
- Plan overlays show legal footprints, open routes, logical queue capacity and overflow, access paths, exposed-cell costs and affected parties. Queue overlays show authoritative admitted positions and ordered overflow; they do not imply that passengers occupy or block floor cells. Forecasts are not guaranteed outcomes.
- At `StartShift`, the layout, purchases, stock allocation and installed policies freeze until resolution. During a shift, pause, speed and inspection do not alter outcomes. Reroute and Priority Call are the limited Dispatch Orders. After Queue Marshal is unlocked and installed, one additional free, forecast-gated policy pivot is available while paused; it applies at the first resumed tick boundary and never changes parties already waiting or being served.
- The route map is a separate campaign/network screen, not a zoomed-out continuous world. It shows which terminals are commissioned, each station's demand and operating mode, current cycle outcome, settled income and bottleneck. A Network Cycle advances each commissioned Focus or Automated station on the same 180-second clock; Standby stations do not operate or earn. Shared stock and fixture changes happen during planning before the cycle snapshot.

## Functional visual progression

| Authored milestone | Functional visual state | Meaning shown without new rules |
|---|---|---|
| Opening Tinbell, `TINBELL_01` | 12×8 floor, ticket service, one gate, first departure and actual queue/service report. | First connection and service flow; no structure is granted as a reward. |
| First purchases and early acts | Actual Queue Rails, ticket kiosk, stock markers, fixture levels and applicable forecast/report deltas. | Queue capacity, parallel ticket processing, inventory planning and upgrade scope. |
| Slate Steps act | Existing pier-divided plan, step-free route, Queue Marshal policy labels and permitted dispatch orders. | Policy selection and dispatch decisions; forecasts remain forecasts. |
| Gull Market, `GULL_01` | Parcel request/stock ledger, Parcel Locker when built, market lanes and pre-authored Gate B activation state. | Parcel service, optional sales and inventory rules. |
| Driftwood Quay, `DRIFT_06` | Exposed-cell weather cost, covered walkway footprint, Coastal Cover effect and route/access overlay. | Exact weather mitigation on applicable cells. |
| Network commissioning after `TINBELL_06` | Five connected route nodes accrue as authored campaign acts clear; one Focus and saved Automated/Standby states, shared cycle clock and actual reports. | Active-cycle service and settlement; no offline earnings or independent terminal clocks. |
| East-wing purchases | Each terminal remains on its authored base until purchased; board changes 12×8 → 14×8 → 16×8 with +16 legal cells and one build-slot pair per stage. | New functional placement choices. Atmospheric skyline/background scale is visual-only and does not change board, routes or capacity. |
| Lantern Harbor, `LANTERN_06` | Fifth terminal, authored gate approaches, saved policies and all five network nodes. | Completed regional route using established systems. |
| Coastal Service Charter | Five ordered slots, each resolves all five terminals; one Focus plus four Automated remotes on one 180-second clock. | Preparation, live policy activity, committed terminal results and existing medal criteria; no new reward or economy mechanic. |

## Sound and feedback

A departure horn marks cutoff; distinct cues signal queue entry, service completion, boarding, missed departure and dispatch order acceptance. Rain ambience appears during coastal-rain operations; the weather-rush coastal squall adds its authored wind/rain layer. Sound never carries required information alone; the UI also labels route, stock, access and gate state.

## Persistence and Coastal Service Charter

Campaign layouts, purchased fixtures, placements, inventory, Trust, Credits, terminal unlocks, research, policies, Route Reputation and Charter attempt records persist. Arrivals, queues, dispatch orders and weather reset on a new run. Challenges and free play save local results separately and never award campaign CR or TR. Replaying a cleared operation changes only its best result; no terminal grants stock on unlock. Network income settles only from resolved active-cycle events, with stable cycle-scoped claims.

After all five terminals are commissioned, the **Coastal Service Charter** runs its fixed five-slot contract/weather/stock sequence. Each 180-second slot resolves all five terminals; Focus rotates Tinbell Pier, Slate Steps, Gull Market, Driftwood Quay, then Lantern Harbor. The other four must use saved legal Automated policies. Standby or invalid policy blocks start. There are exactly 25 local terminal results across an attempt. Slot contracts and optional stock profiles remain those authored in `content_database.json`; show actual inventory and events, not projected stock as fact. The fixed schedule is described in the [Visual Progression Specification](../09_Art_and_Audio/VISUAL_PROGRESSION_SPECIFICATION.md).

Use the existing result and medal rules: Bronze requires at least 75% network on-time people and 60% at each terminal; Silver 85% network and 75% each; Gold 95% network and 85% each, plus valid step-free routes in all 25 terminal-cycles. Pool unique people over the 25 results for the network rate and separately over each terminal's five results; do not average percentages or combine attempts. The Charter grants no flat CR/TR, trophy, expansion, or other new reward. An interrupted uncommitted slot resumes with its same seed and IDs without settlement; a committed result remains final for that slot. A retry is a new five-slot attempt, preserving campaign assets, previous settlements and result history.

## Related art and production references

- [Architectural Kit Specification](../09_Art_and_Audio/ARCHITECTURAL_KIT_SPECIFICATION.md) — shared harbor modules, boundaries and authored-grid preservation.
- [Color and Lighting Bible](../09_Art_and_Audio/COLOR_AND_LIGHTING_BIBLE.md) — spectral water, amber emphasis and readability hierarchy.
- [Art Direction Bible](../09_Art_and_Audio/ART_DIRECTION_BIBLE.md) — current shared art direction and production visual contract.
- [Spectral Vessel Design](../09_Art_and_Audio/SPECTRAL_VESSEL_DESIGN.md) — vessel silhouette and event-bound presentation.
- [Asset Requirements](../10_Asset_Requirements/ASSET_REQUIREMENTS.md) and [Asset Manifest](../10_Asset_Requirements/ASSET_MANIFEST.csv) — asset scope and IDs.
- [Visual Reference Index](../09_Art_and_Audio/Visual_References/VISUAL_REFERENCE_INDEX.md) — public-safe source index for visual research and reference handling.
- [Asset acceptance workflow](https://github.com/TomasHusivarga/last-stop-market-design/blob/main/design/PUBLIC_RESEARCH_REFERENCES.md) — production review requirements.
