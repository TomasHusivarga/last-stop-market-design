# World Design — The Evening Ferry Network

**Design status:** Complete provisional setting and spatial specification. Authored layouts and visual states are not runtime-validated scenes.

The [master design](../MASTER_GAME_DESIGN.md) owns the premise. This document owns world scale, terminal identity and spatial rules; [progression](../06_Progression_and_Content/PROGRESSION_AND_UNLOCKS.md) owns operation order and unlocks; [content_database.json](../06_Progression_and_Content/content_database.json) owns exact coordinates and layout data.

## World premise and route

Last Stop Market follows five small island ferry terminals connected by an evening route. The service has restarted after months of quiet. The player plans each hall, places service and automation fixtures, allocates shared stock, and gets people to scheduled departures. Any visible attendants are ambient background figures with no gameplay role.

The story is carried by operations and the changing route map. Tinbell reopens the first connection; Slate Steps brings school groups and commuters into one concourse; Gull Market adds parcels and market traffic; Driftwood Quay tests operations in coastal rain; Lantern Harbor joins the evening service as the regional hub. The player does not control a walking character or explore the islands directly.

The campaign route is Tinbell Pier → Slate Steps → Gull Market → Driftwood Quay → Lantern Harbor. A terminal opens after all six operations in the previous terminal are cleared. Operations have bounded authored schedules and one or two departures; Network Operations run all commissioned terminals over the same fixed 180-second cycle clock. Neither mode simulates an open-water world or pays for paused/closed time.

## Shared terminal geometry

Every terminal starts with a 12×8 grid of nominal 1.5-metre cells (18×12 metres). Network investment can add two east-wing stages, reaching 14×8 and then at most 16×8. Growth comes from opening routes, adding build slots, managing more service interactions and activating optional gate capacity; added floor area does not grant service throughput by itself.

| Terminal | Entrance | Authored gate cells | Fixed feature |
|---|---|---|---|
| Tinbell Pier | (5, 0) | Gate A (6, 7) | Straight starter hall |
| Slate Steps | (5, 0) | Gate A (5, 7) | Two structural piers divide sightlines |
| Gull Market | (5, 0) | Gate A (6, 7), Gate B (10, 7) | Two fixed parcel shelves; Gate B is inactive until installation |
| Driftwood Quay | (5, 0) | Gate A (6, 7), Gate B (9, 7) | Three-column exposed center crossing; Gate B is inactive until installation |
| Lantern Harbor | (5, 0) | Gate A (3, 7), Gate B (9, 7) | Two separated approaches; Gate B is inactive until installation |

The authored starting layouts are 12×8. Coordinates and gate IDs above mirror the content data. East-wing expansion adds exactly 16 legal cells per stage, preserves the existing layout and routes, and unlocks one functional fixture/build-slot pair at each stage. The expansion stages are `east-wing-expansion` and `second-east-wing-expansion`; the final footprint is 16×8. The Second Boarding Gate unlocks at 14 TR and costs 180 CR. Its installation activates the pre-authored Gate B at Gull Market, Driftwood Quay or Lantern Harbor. Gate A remains sufficient to reach the 60% campaign clear; Gate B adds a meaningful assignment and route-space decision and can improve higher-grade performance.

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

## Terminal identities and gameplay roles

### Tinbell Pier — the starter shed

A small timber waiting hall above calm water, with a dock entrance facing one gate. Its open sightlines make route length and queue position easy to compare. Weathered wood, a blue ticket shed and a simple route board establish the shared visual language. Queue rails, a separate ticket kiosk and stock staging visibly change operations. Tinbell teaches ticket flow, step-free routing, optional concessions, transfer order and the first rain forecast.

### Slate Steps — the shared concourse

A stone hall with two fixed structural piers and a legible central aisle. Cool grey stone, yellow wayfinding and bright service identifiers separate ticket and information flows. The stepped approach makes route length, service access, and competing queue capacity choices visible. Operations introduce the Queue Marshal's deterministic policy choices and dispatch orders: Reroute and Priority Call.

### Gull Market — the exchange hall

A brighter harbour exchange with two fixed parcel shelves and a market aisle. Painted dock numbers, restrained produce awnings, parcel cubbies and a marked stock staging area identify its role. The shared warehouse display and market requests use matching product icons. `GULL_01` unlocks Parcel Pickup requests at campaign wave index 13; the Parcel Locker unlocks at 12 TR for automatic parcel service. Finite stock, optional sales, parallel market service and two departures compete for floor space. Gate B exists in the authored layout but only becomes active when the player installs the second-gate fixture.

### Driftwood Quay — the weather route

An exposed boardwalk hall whose fixed three-column center crossing responds to the authored coastal-rain forecast. Wind flags, covered boardwalk segments, storm glazing and warm route beacons communicate exposure and protection. Two vertical segments on the west lane remove five exposed-cell delay ticks per party while preserving the authored two-cell step-free route; the cover is a walkable overlay. Coastal Cover reduces rain delay on every exposed cell and combines with local walkway coverage on the weather-rush squall. Its 280 CR total and six-cell footprint compete with other fixture investments and build space. Wet-floor decoration has no effect outside the authored rule, and no random gust or hidden slipperiness affects passengers. Gate B is laid out but inactive until installed.

### Lantern Harbor — the network hub

The capstone has the same 12×8 floor but feels larger through two separated gate approaches, warm lanterns, a large route board and converging passenger needs. Gate A and Gate B have different shapes and labels; passengers and UI show departure and gate explicitly. Gate B is present but inactive until purchased and installed. Without it, both departures can use Gate A and meet the 60% clear; with it, players can split feasible assignments and pursue higher medals. The final act combines known systems rather than adding a last-minute mechanic.

## Camera and interaction

- Use one fixed elevated three-quarter 2.5D camera; never rotate it. The default view frames the full current terminal footprint, from 12×8 through 16×8. Zoom ranges from 0.75× to 1.50×, and panning is clamped to the hall bounds plus a half-cell margin.
- The player selects fixtures from a compact tool tray, drags them onto the grid to preview placement, rotates supported modules in 90-degree steps, and confirms or cancels before committing. Selecting and interacting with fixtures or parties uses direct pointer or focused-grid input; interaction distance is not applicable because there is no player avatar.
- Selecting a passenger group highlights its service sequence, current queue, departure, gate and access needs.
- Plan overlays show legal footprints, open routes, logical queue capacity and overflow, access paths, exposed-cell costs and affected parties. Queue overlays show authoritative admitted positions and ordered overflow; they do not imply that passengers occupy or block floor cells. Forecasts are not guaranteed outcomes.
- At `StartShift`, the layout, purchases, stock allocation and installed policies freeze until resolution. During a shift, pause, speed and inspection do not alter outcomes. Reroute and Priority Call are the limited Dispatch Orders. After Queue Marshal is unlocked and installed, one additional free, forecast-gated policy pivot is available while paused; it applies at the first resumed tick boundary and never changes parties already waiting or being served.
- The route map is a separate campaign/network screen, not a zoomed-out continuous world. It shows which terminals are commissioned, each station's demand and operating mode, current cycle outcome, settled income and bottleneck. A Network Cycle advances each commissioned Focus or Automated station on the same 180-second clock; Standby stations do not operate or earn. Shared stock and fixture changes happen during planning before the cycle snapshot.

## Visual progression

| Stage | Visible change | Operational meaning |
|---|---|---|
| Opening Tinbell | Ticket desk, single gate, open schedule board | One service route and one departure |
| Early upgrades | Queue rails, distinct ticket kiosk line, stock markers | Queue capacity, parallel ticket processing, inventory planning |
| Gull Market | Parcel wall, staging area, second market lane, second gate position | Parcel stock, optional sales and gate activation choice |
| Driftwood Quay | Covered path sections, rain forecast lights, exposed-cell markings and inactive Gate B | Weather-aware routing and infrastructure investment |
| Network commissioning | Five linked terminal markers, demand/reputation and Focus/Automated/Standby states | Active-cycle network income and saved remote policies |
| East-wing growth | Two 16-cell stages with new functional build-slot pairs | More placement choices without hidden service throughput |
| Lantern Harbor and Charter | Two labeled gate approaches, split departure boards, five-terminal map and Charter progress | Gate assignment, coordinated automation and a five-cycle network challenge |

Decorative growth alone does not count as progression. Each visible addition corresponds to a service, route option, capacity, automation policy, stock choice or terminal identity. Art materials are owned by [Art Direction](../09_Art_and_Audio/ART_DIRECTION.md).

## Sound and feedback

A departure horn marks cutoff; distinct cues signal queue entry, service completion, boarding, missed departure and dispatch order acceptance. Rain ambience appears during coastal-rain operations; the weather-rush coastal squall adds its authored wind/rain layer. Sound never carries required information alone; the UI also labels route, stock, access and gate state.

## Persistence

Campaign layouts, purchased fixtures, placements, inventory, Trust, Credits, terminal unlocks, research, policies, Route Reputation and Charter attempt records persist. Arrivals, queues, dispatch orders and weather reset on a new run. Challenges and free play save local results separately and never award campaign CR or TR. Replaying a cleared operation changes only its best result; no terminal grants stock on unlock. Network income settles only from resolved active-cycle events, with stable cycle-scoped claims.

## Persistent network and Coastal Service Charter

After `TINBELL_06`, Network Operations commission the terminals as their campaign acts are cleared. A player selects one Focus station; every other commissioned station uses its saved policy when set to Automated. Ordinary Network Cycles allow Standby, which earns nothing. All commissioned stations use the same contract, generated local demand and 180-second cycle. The world map shows how the active cycle converts stock, upgrades and automation into service outcomes and Credits.

After all five terminals are commissioned, the **Coastal Service Charter** runs five fixed contract/weather/stock profiles. Every Charter cycle runs all five terminal operations: one Focus terminal rotates through Tinbell, Slate, Gull, Driftwood and Lantern, and the other four must be Automated. The route and profile sequence is disclosed before entry. Player decisions are made between cycles through terminal layouts, upgrades, stock and saved policies, plus permitted interventions at the current Focus. A Charter attempt records exactly five cycle slots and 25 local terminal results; each completed attempt is scored independently. An interrupted cycle before commit resumes with the same IDs and seed without settlement. A committed result remains final for that slot; retrying the challenge requires a new five-cycle attempt and does not erase prior balances, assets or result history. The network on-time rate pools unique people across the attempt's 25 results, with a separate rate for each terminal's five results. No result or denominator is carried across attempts.
