# MASTER GAME DESIGN — Last Stop Market

> **Current design · D-058** — Run five island harbors in real time. Each crossing earns the home shore’s offerings at the Reaper. Invest locally or combine offerings from several working ports. Help while staff keep serving, or let the network run. [Implementation table and examples](05_Economy_and_Balancing/RIVER_BALANCE.md) · [Real-time rules](REALTIME_RIVER.md). Earlier shift rules below are historical.

**[D-060 · Player-built docks](REALTIME_RIVER.md#building-a-dock).** Start with the Tinbell site. Place every operating stand, including the first ticket desk. Buying another site grants equipment for placement. Open after services and paths are ready. Keep existing layouts. The current playable layout is a test fixture.

## Previous design reference

- **Version:** 1.4 — Spectral River Harbor visual integration
- **Date:** 2026-12-14
- **Design completion:** The incremental redesign is selected and its canonical specifications, data, schemas, bounded model reports, and presentation are assembled; remaining design and model gaps are tracked in project status
- **Technical validation:** Recorded reference-model, simulation, schema, and research checks cover bounded synthetic cases; Unity runtime parity, save migration, player behavior, commercial evidence, and production approval remain unverified
- **Gameplay validation:** Not tested with players
- **Commercial validation:** Not established
- **Production readiness:** Not approved

## 1. Game identity

**Last Stop Market** is a single-player, active incremental-management game about rebuilding a ferry service across a supernatural river in the afterlife. The player expands five authored terminals, arranges service fixtures, manages a small concession stock, improves passenger flow, unlocks automation, and makes dispatch decisions while deterministic ferry shifts run.

The player fantasy is to become the practical operator whose small improvements reconnect crossings along a spectral river. Growth is visible in the route map, each terminal's fixtures and queues, the range of spirit travelers' needs, and how much of a shift can run automatically. The game progresses when the player starts and completes operations; there is no idle, offline, wall-clock, or unattended earnings.

**30-second pitch** Five ports take in the newly departed. You run the ferries that take them onward. A little ghost is still waiting for a ticket when the last bell rings. Can you get them aboard? After the boat leaves you can move the counter, open a shortcut or put someone else in charge of the queue.

### Where do the ghosts come from?

Each dock is a way into the same afterlife. At Tinbell Pier a little glass bell drifts through the arch. At Slate Steps the stone terraces by the waterfall lift apart and a tiny version of them floats into line. You can tell which port you’re visiting just by looking at the crowd.

Everyone already has a boat to catch. Check the time on their ticket and what they still need. You can call them forward or change their path to the gate. You never choose an afterlife for them.

The [five shores and crossing rules](07_World_Design/WORLD_DESIGN.md#five-shores-and-crossing-rules) follow D-054. The arrival terminal determines the model. The schedule determines boarding. The far bank stays a mystery.

| Target | Provisional design target |
|---|---|
| Platform | Windows PC / Steam, single player, offline-capable |
| Controls | Mouse and keyboard; full controller mapping specified in UI/UX |
| Engine | Unity 6000.6.12f1, URP, C#; reconfirm project version before implementation |
| Campaign | 5 terminals, 30 authored operations, 12 authored challenges, 3 bounded free-play templates, repeatable Network Operations, five-cycle Coastal Service Charter, 8 local achievements |
| Authored campaign simulation time | 60 simulated minutes at 1×; this is authored simulation time, not wall-clock completion time |
| 1× campaign plus first Coastal Service Charter | About 2h45–4h15 estimated wall-clock time (167–252 minutes modeled; 2h47–4h12 calculated), as a planning hypothesis only. It assumes 30 operations with 2–3 minutes of planning/reporting each, 8–12 three-minute Network Cycles including the five Charter cycles with 1–2 minutes of planning/reporting each, and a 10–20% retry allowance; no measured playtime exists |
| Optional mastery/network play | Unestimated |
| Intended session | 15–30 minutes, typically one to three operations; planning hypothesis |
| Price | US$12.99–14.99 test range only; no willingness-to-pay evidence |
| Business model | Premium purchase; no ads, microtransactions, or live-service requirement |

The name, audience, duration, price, and commercial viability remain hypotheses. Existing market work shows adjacent management and timetable games; it does not prove demand or differentiation.

**Target audience:** players who enjoy compact management and logistics puzzles, readable deterministic systems, small-scale building, and visible automation. The presentation should feel mysterious and humane while deadlines create clear stakes. It is not designed around reflex tests, combat, punishing asset loss, long idle waits, or extensive retail catalog management.

**Emotional arc:** curiosity at a quiet crossing, satisfaction when a queue clears, reassurance from predictable rules, pride as the river route map connects, and confidence as earlier terminals run under policies the player set. The Coastal Service Charter tests whether those choices support the whole network. Missed departures prompt a retry or targeted investment; they never erase a terminal or create debt.

**Design USP to test:** ferry arrivals and departure cutoffs make terminal layout, optional service, stock, and automation part of one earned-growth loop. It is a proposed distinction from broad store-management and timetable-only games, not a claim of market uniqueness.

**Difficulty philosophy:** teach one rule at a time, show causal forecasts and reports, and make the 60% campaign clear attainable with free baseline layouts. Higher medals are optional mastery. Assistance extends deadlines after repeated failures and offers a legal baseline plan; it can be disabled. Challenge difficulty comes from explicit restrictions, not hidden timing changes.

## 2. Concept decision and evidence

The four-wave flow-puzzle version is superseded as the intended product. It was too small to deliver the user's requested growth, automation, and endgame. The ferry-terminal premise is retained and rebuilt as a network-management game because the schedule, passenger flow, and terminal space give upgrades and automation a visible operational purpose. This is a creative design decision, not a proven concept ranking.

The evidence base remains bounded: the concept library has incomparable cards, competitor samples are targeted and nonrandom, and no player study or commercial test exists. The 11-game incremental comparison matrix, source memos and independent review are in the [research repository](https://github.com/TomasHusivarga/last-stop-market-design/blob/main/design/PUBLIC_RESEARCH_REFERENCES.md) and its `research_memos/goal_incremental_*` files; the transfer choices remain design hypotheses. See [Research Synthesis](01_Research_Synthesis/RESEARCH_SYNTHESIS.md), [Concept Evaluation](02_Concept_Evaluation/CONCEPT_EVALUATION.md), and the [research status](https://github.com/TomasHusivarga/last-stop-market-design/blob/main/design/PUBLIC_RESEARCH_REFERENCES.md). Do not use prior audit language that says progression is intentionally deferred as the current product scope; those audits remain historical evidence about the earlier pilot-only draft.

## 3. Design pillars

1. **Every shift has an operating choice.** The player can identify which passenger, queue, service, or departure a setup change will help before pressing Start.
2. **Growth solves a new problem.** A service upgrade, market lane, second gate, bounded terminal wing, policy, or route unlock changes capacity or the decision the player makes.
3. **Automation moves attention upward.** The player sets a policy and sees it work. Network Operations lets an automated terminal complete a real active-cycle contract while the player focuses elsewhere; unattended or closed-game time earns nothing.
4. **The simulation teaches visibly.** The route forecast, queue state, dispatch order, and report use the same authoritative rules and show why an outcome occurred.
5. **Access is operational design.** Step-free paths and service reachability are explicit invariants, previewed and enforced after every layout change.

## 4. Core loop

`Review the network → choose a contract and focus terminal → configure local and automated stations → run and intervene → settle each terminal → reinvest in capacity, commerce or automation → grow demand and commission routes`

### Between operations

- In the authored campaign, select the current terminal and operation. After Tinbell is commissioned, choose a repeatable Network Cycle and its focus terminal; set each other commissioned terminal to Automated or Standby.
- Read arrivals, passenger needs, departure cutoffs, weather forecast, network demand, projected remote results, and each station's last-run bottleneck.
- Place, move, rotate, or remove fixtures on the current bounded terminal footprint; inspect route, queue, capacity, expansion, and step-free previews.
- Buy stock from the shared warehouse and allocate it to this terminal. Purchases show wholesale cost, likely demand, remaining balance, and storage capacity before confirmation.
- Install an unlocked fixture or automation module; set policy for queue selection, stock par levels, or gate assignment.
- Select up to two planned dispatch orders for the focused shift. The Dispatch Board upgrade raises the local allowance; automated stations follow their saved policies.

Setup has no wall-clock timer. Invalid placements are blocked with the specific cells, route, or service they would affect. Purchased fixtures can be salvaged for 80% of their purchase cost before a shift starts; completed operations cannot be rolled back.

### During an operation

- Each operation runs on a deterministic 0.25-second tick. A Network Cycle lasts 180 simulated seconds; commissioned automated stations run independent local operations against the same global cycle clock. The player can pause instantly and switch between 1×, 2×, 4×, and 8×; 1× is the default.
- Passenger parties walk, queue, complete their required services in order, and board at or before their assigned cutoff. Optional concessions can be skipped without blocking campaign completion.
- The player may spend a planned Dispatch Order by selecting one legal intervention. **Reroute** moves up to two waiting parties to a compatible service point or gate only when the preview predicts a lower completion time. **Priority Call** moves one eligible party to the front of its current queue without skipping required services or accessibility rules. Invalid orders do not spend a token.
- The player may intervene in the focus terminal under its installed policy and may inspect every automated terminal's choices and forecast. Queue Marshal retains one qualifying paused policy pivot in an authored or focus-terminal operation; the selected policy commits on resolution and reverts on interruption. A saved policy may also be changed between cycles. Remote terminals use their saved policies for the full cycle and receive no manual orders or pivot.
- Automation follows its selected policy only when its eligibility, path, capacity, stock, and affordability conditions are true. The UI shows every automated choice and blocked action.
- There is no permanent failure, debt, or asset loss. A missed departure lowers the result; it does not destroy the campaign.

### After the operation

Each terminal report shows exact boarded and missed people, queue and walking delay, service requests, goods sold, dispatch orders, cycle-scoped revenue, Trust/mastery changes and a causal bottleneck. The Network Cycle report compares focus and automated stations, active minutes, demand tier, capacity, stock margin, investment payback and next bottlenecks. A replay of a cleared authored operation can recover a missing 95% Trust claim once, but never repeats its Credits, sales or stock transactions.

## 5. Simulation contract

All authored campaign schedules are deterministic and require no random seed. The simulation owns the result; animation and UI render immutable snapshots. The fixed update order is:

1. Apply player commands committed for the current tick.
2. Spawn authored arrival groups whose time equals the current tick.
3. Complete service actions due on this tick and commit completed sale requests.
4. Advance parties with an already assigned destination by one path step using the selected route and movement cost. A party without a destination remains in place this tick.
5. Admit parties that reached a service access point when a logical waiting position is available. If its queue is full, retain the party in that provider's FIFO overflow list at the approach marker with its original arrival sequence and patience clock. Queued and in-service parties do not occupy or block navigation cells.
6. In one post-movement, post-admission phase, assign a service or gate destination to each eligible unassigned party using its active policy, then start the next FIFO service action at each available service point. A newly assigned party begins moving on the next tick. No other phase assigns service jobs or starts them.
7. Resolve each gate's FIFO queue at its departure cutoff. Boarding is instantaneous; a party boards only if all mandatory services are complete and its full people count fits the gate's remaining capacity. Each gate has 20-person authored base capacity, raised to a maximum of 28 by Gate Throughput upgrades. Parties stay intact, and a head party that cannot fit blocks later parties from bypassing it. The `second-boarding-gate` fixture activates Gate B's prelaid route and separate FIFO queue without changing the map; it does not speed boarding. Gate A and Gate B capacity are independent for each departure.
8. Update the terminal report snapshot and advance the shared cycle tick. Across terminals, process terminal IDs in stable ordinal order; local event order remains as defined above.

Each party has a stable ID scoped to its authored operation or `(cycleId, terminalId)`, people count, arrival tick, ordered mandatory-service list, optional requests, assigned departure, and accessibility requirements. Ties use earliest scheduled departure, shortest remaining path, then stable party ID. Service queues are FIFO except for an explicit dispatch command. Parties stay together. The simulator never teleports a party around a static obstacle or silently drops a request. Service `queueSlots` count admitted waiting-party positions, with one whole party per slot; active work is separate, and forecasts/reports show the people represented. Static fixtures and walls block grid routes; passenger overlap never changes movement time or access. Gate capacity is counted in people. D-050 policy assignment first ranks departures with positive Gate A overload by largest overload (then cutoff and departure index), assigns the largest whole party that fits Gate B (stable arrival, admission, and party-ID ties), and recomputes gate loads before the next selection. If no departure is overloaded or Gate B cannot accept a whole party, retain D-049's earliest-first party selection. Assignment preserves the scheduled departure and cutoff.

## 6. Economy

The economy uses two campaign values and a bounded stock inventory:

- **Credits (CR)** pay for stock and fixture purchases. The campaign starts with 120 CR. The wallet cannot fall below zero.
- **Network Trust (TR)** is a cumulative unlock measure, not spendable currency. It grants 1 TR per first clear and one additional point the first time any result for that operation reaches 95%, including a later replay. Maximum authored campaign availability is 60 TR.
- **Stock** is Harbor Tea, Oat Cakes, and Parcel parcels. Base capacity is 24 total owned crates across the warehouse and all terminal stores, with a separate 24-crate shared-warehouse location cap. The two campaign-wide Warehouse Capacity research levels raise each cap by four, up to the economy-defined 32-crate limits. Orders are paid before a run; a crate is consumed only when its matching request is served.

### Settlement rules

- Pay 2 CR for each person who boards on time. Authored campaign claims remain once per person per authored operation; repeatable claims are once per stable `(cycleId, terminalId, personId)`. A failed attempt can settle eligible events once; retrying the same cycle cannot repay the same traveler.
- A first clear requires `onTimePeople * 100 >= 60 * totalPeople`. It grants 12 CR and 1 TR once.
- An authored operation grants 1 additional TR once when any result reaches 95% on-time. A later mastery replay pays no Credits, sales or stock transaction.
- Pay the listed sale price for each served concession request. Its stock purchase cost was already paid when ordered. Sale and stock-consumption claims are once per stable authored request or repeatable cycle request.
- Failed attempts keep valid fares, completed sales and paid stock under exact-once claims. They earn no first-clear bonus. Repeatable cycles do not award Trust or a flat stipend.
- Challenge and free-play results save local medals/best scores and do not award campaign Credits, Trust, or stock. Free-play best records are keyed by template, generator version, intensity band and seed, and preserve each field used in the score comparison.

Only a player-started Network Cycle generates repeatable income. There is no payment between operations or while the game is closed. Demand grows only through resolved operation results and is capped per terminal. The fare and reward schedule is designed to let the player recover without debt or asset loss. A legal no-purchase path must remain through every 60% authored clear; its accessibility does not remove the later payoff from investing in throughput, commerce, expansion and automation. Existing retry assistance remains available and can be disabled.

The exact constants, prices, caps, and unlocks belong to [`economy.json`](05_Economy_and_Balancing/data/economy.json) and are provisional until route outcomes and human play are measured. See [Economy and Balancing](05_Economy_and_Balancing/ECONOMY_AND_BALANCING.md).

## 7. Upgrade and automation design

Trust unlocks research; Credits buy its installation. The four branches are Passenger Flow, Commerce, Automation and Network. The catalog contains 24 distinct research nodes and 36 purchase levels. Every level changes an operational choice, capacity, throughput, inventory decision, accessibility/resilience, demand, or player responsibility. All values, effects, prerequisites, scope and stacking rules live in `economy.json` and the economy specification.

| Branch | Choices |
|---|---|---|
| Passenger Flow | Improve ticket/check-in throughput, add gate capacity, preserve step-free service, and expand bounded terminal floor space. |
| Commerce | Choose separate market capacity, goods handling, stock par and demand forecasts; orders still cost CR and unsold stock remains bounded. |
| Automation | Select queue and gate policies, automate repeatable remote operations, and spend fewer manual interventions without losing the live focus station. |
| Network | Grow local demand, commission terminals, share forecasts and connect productive routes with capped additive synergies. |

Automation never changes authored arrival times, service order, boarding cutoffs, or accessibility requirements. Policies have explicit priorities and deterministic tie-breaks. The player can override a policy with a dispatch order; an override does not permanently rewrite the policy.

### Lantern Lines · campaign perks

[Lantern Lines](06_Progression_and_Content/LANTERN_LINES.md) adds six lines of ten perks alongside paid research. One point per first clear plus one per terminal with three mastered operations yields 30–35 points. Mix lines, choose one of two specialties per line and rebuild for free between shifts. The Charter freezes the build for all five slots. D-052 defines this design extension. Existing economy data, save schemas and simulation results exclude it.

## 8. Campaign and complete player journey

The campaign is five authored acts of six operations each. Terminal completion opens the next route and commissions its layout into the active network. Each hall begins at 12×8 and can expand twice to 16×8; every added cell and build slot is validated for routes and step-free access. Scale comes from the network map, additional routes and gates, growing local demand, active service systems, passenger mixes and connected terminal policies—not a sprawling free-build city.

| Act | Terminal | What the player learns and does | Growth and act finale |
|---|---|---|---|
| I — First Crossing | Tinbell Pier | Learn arrivals, ticket flow, step-free routing, an optional concession, transfer information, and a real rain route. Buy the first useful throughput improvement. | Commission Tinbell, open the first Network Cycle, and compare the authored operation with a repeatable contract. |
| II — Shared Concourse | Slate Steps | Place a second service point, compare walking distance with information-first service wait, manage late arrivals, compare a ticket desk with an independent kiosk, and configure the first saved terminal policy. | Commission Slate Steps, then run one terminal in focus while Tinbell completes an automated operation. |
| III — Market Transfer | Gull Market | Allocate limited tea/snack/parcel stock, decide when optional sales are worth the time, unlock parcel pickup automation, and handle two departures. | Reconcile inventory and protect both departure windows in Market Close. |
| IV — Weather Line | Driftwood Quay | Read a deterministic weather forecast, route step-free parties, place cover only where it matters, and tune a stock/queue policy across two cutoffs. | Clear Storm Release with demand split across both departures and an explicit resilience choice. |
| V — Regional Hub | Lantern Harbor | Assign parties to two gates, coordinate transfers, combine concession and parcel demand, configure a regional policy, then handle the live bottleneck while other terminals run automatically. | Clear The Last Ferry and prepare the five-terminal Coastal Service Charter. |

Each terminal's six authored operations use this rhythm: introduce a need, expose a route or service choice, combine it with a known rule, teach an automation option, create a mixed-load test, then ask for mastery with the region's new capability. The full wave-by-wave definitions live in [Progression and Unlocks](06_Progression_and_Content/PROGRESSION_AND_UNLOCKS.md) and [content database](06_Progression_and_Content/content_database.json). Each operation must state its new decision, expected feedback, prerequisite capability, reward, layout/accessibility check, and failure explanation.

### Endgame: Coastal Service Charter

After the final campaign operation, the player can attempt a five-cycle regional operating objective. Every cycle runs all five terminals with their actual campaign layouts, stock, upgrades, reputation and policies: one focus terminal accepts player intervention, the other four run their saved automated policies, and Standby is unavailable. The fixed focus/profile schedule is shown before entry; players plan layout, upgrades, stock and policies between cycles and intervene only at the current focus. Five deterministic load, weather and stock profiles require the player to balance the network rather than solve one more isolated hall. Each attempt has five ordered slots and 25 terminal-cycle results. An interruption before commit resumes the same slot seed, party manifest and IDs without settlement. A committed result, even if poor, is final for its slot; the player completes all five slots before starting another attempt, and cannot abandon or reset a run mid-sequence. Medal network percentages use total unique on-time people divided by total unique generated people across that attempt's 25 terminal-cycles; each terminal percentage uses the same pooled calculation across its five results. Party membership and person counts are frozen by the seeded manifest. Bronze requires at least 75% network on-time and no terminal below 60%; Silver requires at least 85% network-wide and 75% at every terminal; Gold requires at least 95% network-wide, 85% at every terminal, and valid step-free paths in every result. Automation is required for every medal as part of Charter participation. Each attempt records its own medal and results; the best completed medal is stored separately without pooling attempts. Resolved cycles earn ordinary active-cycle fares and sales once per new cycle. The final screen shows each terminal's contribution, active-cycle income and the connected service map.

### Post-completion

The 12 authored challenges remain on a challenge board with fixed loadouts and distinct restrictions. Three bounded seeded free-play templates remain available; their deterministic generator also informs repeatable Network Cycle contracts, but the modes keep separate records and reward rules. Eight local achievements record selected campaign, challenge, Charter and free-play milestones without granting repeated CR or TR. Steamworks achievement submission remains unimplemented. Players can revisit a completed operation for practice and recover its unclaimed 95% mastery Trust once; it creates no repeat Credits, sales or stock claims. There is no prestige reset, forced daily task, online leaderboard or live-service cadence.

## 9. Campaign content scope

The retained 30-wave catalog is rewritten to implement the act sequence above. Existing useful passenger profiles, service requests, layouts, and names are inputs rather than proof of balance. In particular, Tinbell rain must apply a real rule; Slate priority work must use the defined Dispatch Order; and at least one Lantern operation must make the second gate materially useful. No wave may rely on a flavor-only constraint or a player-unreachable purchase.

The twelve challenges are: One Queue Only, Straight to the Gate, Four Moves to Change, Clear Aisle, Six Crates, Transfers First, Single Gate, Manual Service Shift, Open to the Wind, Small Grant, Family Hour, and Clean Run. Small Grant tests an early purchase with a measured service-throughput effect, not inert logical queue capacity. Each challenge keeps structured objective thresholds, fixture restrictions, starting inventory, layout and reward state. They award medals only.

## 10. Art, audio, and interface direction

**Spectral River Harbor** connects five imagined afterlives in a timeless, premodern world. Tinbell opens on a Greek-inspired cypress coast. Slate Steps descends into a Maya-inspired forest sinkhole. Gull Market spreads across an Egyptian-inspired river delta. Driftwood shelters beneath a Norse-inspired winter fjord. Lantern Harbor ends the journey among Japanese-inspired maple islands. Each port has its own skyline, boat construction, weather treatment, soundscape and visible upgrade path. The whole game shares the painted finish, angular silhouettes, mint spirit light, warm lamps and luminous river of the original concept set. D-053 replaces the requirement to repeat one Gothic building kit across all five shores.

Keep one fixed elevated three-quarter orthographic gameplay camera and the authored 12×8 board with only the purchased 14×8 and 16×8 expansions. Large silhouettes, service fronts, boarding gates, routes, passengers, and continuous step-free paths must remain readable at gameplay scale. Use shape, icon, pattern and labels alongside color; reserve the strongest emission for meaningful states and committed events. Concepts may guide mood and composition, but they are not gameplay screenshots, exact layouts, Unity-render evidence, or production-approved assets. The supplied production sheet is an internal visual authority and is not included in the public mirror.

Operational overlays continue to show passenger groups, queues, routes, access lanes, service radii, gate cutoffs, stock, automation and Dispatch Orders. The primary view combines the live board with the existing schedule strip, Credits/Trust, stock, terminal selector, automation policies and dispatch-order counter. The after-action report still ties a lost boarding to its largest causal queue, travel path, service order or stock shortage.

Audio is layered by operating state: sparse river and dock ambience during planning; distinct arrival, service-complete, stock-low, dispatch, boarding and cutoff cues during a run; restrained music that grows with the connected network; and clear motifs for upgrades and chapter completion. Every operational cue has a caption or persistent visual equivalent; no required information is audio-only.

The detailed authorities are [Art Direction Bible](09_Art_and_Audio/ART_DIRECTION_BIBLE.md), [Visual Progression Specification](09_Art_and_Audio/VISUAL_PROGRESSION_SPECIFICATION.md), [Game Feel Specification](09_Art_and_Audio/GAME_FEEL_SPECIFICATION.md), [Audio Design](09_Art_and_Audio/AUDIO_DESIGN.md), [Architectural Kit](09_Art_and_Audio/ARCHITECTURAL_KIT_SPECIFICATION.md), [Color and Lighting](09_Art_and_Audio/COLOR_AND_LIGHTING_BIBLE.md), [Character Design](09_Art_and_Audio/CHARACTER_DESIGN_GUIDE.md), [Spectral Vessel Design](09_Art_and_Audio/SPECTRAL_VESSEL_DESIGN.md), [Material and Shader Specification](09_Art_and_Audio/MATERIAL_AND_SHADER_SPECIFICATION.md), [Thematic System Mapping](09_Art_and_Audio/THEMATIC_SYSTEM_MAPPING.csv), [Animation and VFX Manifest](09_Art_and_Audio/ANIMATION_AND_VFX_MANIFEST.csv), [Asset Requirements](10_Asset_Requirements/ASSET_REQUIREMENTS.md), and [Asset Manifest](10_Asset_Requirements/ASSET_MANIFEST.csv).

## 11. Technical and production target

Use a pure C# deterministic domain simulation with authored, validated content; Unity presents it but does not own its outcomes. The campaign is offline-first and has no online dependency. Campaign checkpoints persist the versioned profile, currencies, inventory, unlocked capabilities and achievements, per-terminal fixtures and policies, resolved retry-failure counts, earned passenger/sale claims, cleared operations, best results, and challenge medals. UI, accessibility, input, audio, graphics, focus, power, and retry-assistance settings live in a separate versioned per-installation JSON sidecar, not campaign slots. The save system must migrate prior versions and recover a corrupt slot from a verified backup. No mid-wave save is required for the initial commercial target; suspend/restart returns to the between-shift plan.

Each local operation caps at 32 parties and 48 people, with no more than two gates. Total owned stock starts capped at 24 crates and can rise to 32 through Warehouse Capacity research; the shared warehouse has its own 24-to-32-crate location cap. A Network Cycle can run up to five local terminal operations concurrently, uses the same two-departure/180-second clock and 0.25-second tick, and caps generated contract demand at 32 people per terminal. A terminal expands from 12×8 to no more than 16×8. Keep event order deterministic across terminal IDs and within each terminal. Provisional frame targets remain 30 FPS at 1080p Low and 60 FPS at 1080p Balanced; the maximum five-terminal cycle must be profiled before either target is claimed.

Build in risk-reducing increments: deterministic simulation and accessibility invariants; first-terminal vertical slice; all five terminal arcs and economy; automation and endgame; visual/audio production; content and progression QA; release polish and platform checks. The old 43/68/106 person-month estimate covered a different feature set. [The current roadmap](13_Production_Planning/PRODUCTION_ROADMAP.md) gives a provisional solo-development effort range and explicit capacity assumptions; it is not a funded schedule or production approval.

## 12. Assumptions and falsifiers

| Assumption | Selected solution | Why it is the current design choice | Main risk | Future test and change trigger |
|---|---|---|---|---|
| Players enjoy repeated deterministic ferry operations | Five authored terminals with escalating operational combinations | The schedule provides a clear reason that layout and dispatch matter | Runs feel passive or repetitive | Observe prediction, intervention, voluntary retries, and session continuation; redesign if later acts add load without a new choice |
| Growth feels rewarding without idle income | Credits, Trust, physical modules, automation, and route-map expansion are earned through active operations | Keeps progress tied to player decisions and allows exact replayable outcomes | Rewards feel too slow or purely numeric | Measure time to first useful upgrade and player understanding; change grant/cost curve if upgrades are routinely unaffordable or irrelevant |
| Automation preserves agency | Player-selected policies with deterministic behavior and limited manual overrides | Removes queue busywork while retaining layout and exception choices | Automation makes the player a spectator | Compare intervention rates and policy changes; redesign if automation resolves all important conflicts |
| Five terminals make a coherent commercial scope | Thirty authored operations plus twelve challenges and three templates | Uses bounded authored content instead of infinite generation | Content cost exceeds team capacity | Prototype production pipeline and estimate each distinct mechanic; cut repeated variants before unique mechanics |
| The suggested PC market and price can sustain the scope | Premium PC positioning and a provisional US$12.99–14.99 range | Fits the current bounded single-player proposition as a testable hypothesis | Price/value mismatch or weak audience demand | Recheck current store comparisons, run positioning tests, and gather actual conversion evidence before launch pricing |

The complete assumption register is [here](15_Decision_Records/RISK_AND_ASSUMPTIONS_REGISTER.md). The selected network rules and their acceptance evidence are in the [Incremental Progression and Network Contract](15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md). Fun, timing, investment value and player attention remain hypotheses, not reasons to leave the design undefined.

## 13. Product status and gates

| Status dimension | Current state |
|---|---|
| Design completion | The selected direction is recorded in [the redesign contract](15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md); canonical specifications, data, schemas, bounded model reports, research and presentation are assembled, with remaining design/model gaps tracked in [Project Status](PROJECT_STATUS.md) |
| Technical validation | The recorded simulation, schema and research suites passed for the documented synthetic cases; reference reports remain bounded rather than full multistep/global optimization. Unity runtime parity, save migration, player behavior, and platform/build behavior are not established |
| Gameplay validation | Not tested with players |
| Commercial validation | Not established; audience, differentiation, price, retention, and sales remain hypotheses |
| Production readiness | Not approved; proceed through the full-game-derived validation and vertical-slice gates in the production plan |

The original four-wave pilot is retained as a **derived first-play validation slice** for Tinbell, not as the game or the full-game acceptance gate. Completion criteria and project statuses are tracked in [Project Status](PROJECT_STATUS.md), [Validation Results](16_Independent_Design_Audit/VALIDATION_RESULTS.md), the [Production Roadmap](13_Production_Planning/PRODUCTION_ROADMAP.md), [QA Plan](14_Quality_Assurance/QA_AND_TESTING_PLAN.md), and [Final Design Review](14_Quality_Assurance/FINAL_DESIGN_REVIEW.md).

## 14. Authoritative documents

| Topic | Owner |
|---|---|
| Market evidence and concept decision | [Research Synthesis](01_Research_Synthesis/RESEARCH_SYNTHESIS.md), [Concept Evaluation](02_Concept_Evaluation/CONCEPT_EVALUATION.md) |
| Player journey and core play | [Player Journey](03_Player_Experience/PLAYER_JOURNEY.md), [Gameplay Systems](04_Gameplay_Systems/GAMEPLAY_SYSTEMS.md) |
| Economy and balance | [Economy Spec](05_Economy_and_Balancing/ECONOMY_AND_BALANCING.md), [`economy.json`](05_Economy_and_Balancing/data/economy.json) |
| Progression and authored content | [Progression](06_Progression_and_Content/PROGRESSION_AND_UNLOCKS.md), [`content_database.json`](06_Progression_and_Content/content_database.json) |
| World, interface, and production assets | [World Design](07_World_Design/WORLD_DESIGN.md), [UI/UX](08_UI_UX/UI_UX_DESIGN.md), [Art Direction Bible](09_Art_and_Audio/ART_DIRECTION_BIBLE.md), [Art index](09_Art_and_Audio/ART_DIRECTION.md), [Visual Reference Index](09_Art_and_Audio/Visual_References/VISUAL_REFERENCE_INDEX.md), [Game Feel](09_Art_and_Audio/GAME_FEEL_SPECIFICATION.md), [Audio](09_Art_and_Audio/AUDIO_DESIGN.md), [Asset Requirements](10_Asset_Requirements/ASSET_REQUIREMENTS.md), [Asset Manifest](10_Asset_Requirements/ASSET_MANIFEST.csv) |
| Architecture and validation | [Technical Design](11_Technical_Architecture/TECHNICAL_DESIGN_DOCUMENT.md), [System Architecture](11_Technical_Architecture/SYSTEM_ARCHITECTURE.md), [Schema Index](11_Technical_Architecture/schemas/README.md), [Save System](11_Technical_Architecture/SAVE_SYSTEM.md), [Performance Specification](11_Technical_Architecture/PERFORMANCE_SPECIFICATION.md), [Simulation Plan](12_Simulation_and_Validation/SIMULATION_AND_AUTOMATION.md) |
| Production and QA | [Roadmap](13_Production_Planning/PRODUCTION_ROADMAP.md), [Implementation Backlog](13_Production_Planning/backlog/IMPLEMENTATION_BACKLOG.csv), [Release Plan](13_Production_Planning/COMMERCIAL_RELEASE_PLAN.md), [QA Plan](14_Quality_Assurance/QA_AND_TESTING_PLAN.md), [Requirements Traceability](14_Quality_Assurance/REQUIREMENTS_TRACEABILITY_MATRIX.csv), [Player Desk Reviews](14_Quality_Assurance/PLAYER_PERSPECTIVE_REVIEWS.md), [Store and Buyer Desk Review](14_Quality_Assurance/STORE_AND_BUYER_DESK_REVIEW.md), [Final Design Review](14_Quality_Assurance/FINAL_DESIGN_REVIEW.md), [Final Quality Gate](16_Independent_Design_Audit/FINAL_QUALITY_GATE.md) |
| Decisions, assumptions, and partner materials | [Decision Log](15_Decision_Records/DECISION_LOG.md), [Incremental Redesign Contract](15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md), [Risk Register](15_Decision_Records/RISK_AND_ASSUMPTIONS_REGISTER.md), [Partner Overview](17_Game_Presentation/GAME_OVERVIEW.md), [Presentation](https://tomashusivarga.github.io/last-stop-market-design/) |
