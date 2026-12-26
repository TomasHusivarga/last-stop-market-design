# Progression and Initial Release Content

> **Current design · D-058 and D-060** — Buy sites with offerings. [Place the included stands](../REALTIME_RIVER.md#building-a-dock) and confirm access before opening. Opening starts arrivals. The first paid transfer makes a shore operational for further purchases. Progress continues after all five open. [Real-time rules and test cases](../REALTIME_RIVER.md). Earlier shift, unlock and settlement rules below are historical.

## Previous design reference

**Design status:** Complete provisional design specification. Numerical targets are not balanced or playtested. Design completion is separate from gameplay, technical and commercial validation.

Last Stop Market is an active incremental-management game about operating an island ferry network one shift at a time. The player configures each terminal, buys and allocates stock, runs scheduled service, intervenes with limited dispatch orders, then invests in capabilities that introduce new layout, routing, inventory or automation decisions. There is no idle or offline progress.

The [master design](../MASTER_GAME_DESIGN.md) owns the product premise. [GAMEPLAY_SYSTEMS](../04_Gameplay_Systems/GAMEPLAY_SYSTEMS.md) and [economy.json](../05_Economy_and_Balancing/data/economy.json) own simulation and economy rules. [content_database.json](content_database.json) is authoritative for authored operation and challenge data.

## Campaign perk progression

[Lantern Lines](LANTERN_LINES.md) owns the 60 optional perks, build examples, timing, integration rules and playtest gates. Each first clear adds one point. Master three distinct operations at a terminal to add one more there. New tiers open at 1, 4, 8, 13, 19 and 24 clears. The last six operations let players try the specialties before the Charter. Paid research remains separate.

## Progression dependency map

```mermaid
flowchart TD
  S[Start campaign] --> T1[Tinbell: TINBELL_01–06; clear each at 60%]
  T1 --> T2[Slate Steps: SLATE_01–06; clear each at 60%]
  T2 --> T3[Gull Market: GULL_01–06; clear each at 60%]
  T3 --> T4[Driftwood Quay: DRIFT_01–06; clear each at 60%]
  T4 --> T5[Lantern Harbor: LANTERN_01–06; clear each at 60%]

  T1 -.-> R[First-clear and mastery rewards; on-time fare values<br/>and claim thresholds are owned by economy.json]
  T2 -.-> R
  T3 -.-> R
  T4 -.-> R
  T5 -.-> R
  R -. optional installs and research .-> U[Four branches: Passenger Flow, Commerce,<br/>Automation, Network; 24 distinct nodes and 36 purchase levels]
  U -.-> O[Throughput, policies, automation, synergies,<br/>terminal expansion and network-wide effects]

  T1 --> N[Network Operations after TINBELL_06;<br/>each later terminal joins after its act]
  N --> C[Three deterministic 180-second network contracts;<br/>focus terminal plus every commissioned Automated terminal]
  T5 --> P[Post-campaign]
  P --> IR[Coastal Service Charter: five network cycles;<br/>focus rotates through all five terminals]
  P --> CH[12 challenges: unlockAfterCampaign = true; no CR/TR]
  P --> FP[3 bounded free-play templates: local score; no CR/TR]
  T1 -. First Crossing; Gold Crossing .-> A[8 local achievements: first-crossing, rain-route-restored,<br/>evening-network, gold-crossing, relay-bronze, relay-gold,<br/>clean-run-complete, harbor-hopper; 0 CR/TR]
  T4 -. Rain Route Restored .-> A
  T5 -. Evening Network .-> A
  IR -. charter criteria .-> A
  CH -. challenge criteria .-> A
  FP -. template criteria .-> A
```

The solid arrows are authored campaign progression and post-Tinbell network operation. Dashed branches are optional investment or local achievement triggers. The 60% clear rule and all currency/effect values come from the economy data; content data owns the campaign, three network contract mixes, terminal layouts and Charter cycle profiles.

## Campaign rules

- Five terminal acts, six authored operations per act, 30 operations total. Clearing all six operations in a terminal opens the next terminal. Clearing Tinbell also commissions it for Network Operations.
- Every authored operation uses its data-defined clear, silver, and mastery thresholds. First-clear rewards are claimed once; a qualifying first clear can also claim its mastery Trust. Trust is cumulative and non-spendable.
- Fare and first-clear reward values are economy-owned and apply only under their claim rules. Valid claims remain on normally resolved failed attempts. A cleared-wave replay pays no fare or sale, but may award its still-unclaimed mastery Trust after meeting the authored mastery threshold. Trust is awarded once per wave and is not farmable in network cycles.
- After `TINBELL_06`, start a Network Cycle by selecting one of three deterministic contracts and a focus terminal. All commissioned terminals set to Automated operate the same 180-second cycle using their saved plans; standby terminals do not earn. Actual on-time boardings and completed optional sales settle once. Paused and closed time earns nothing.
- Network contract base demand and detailed compositions are in `networkContracts`. Route Reputation's per-level people increment and maximum per-terminal demand are read from `economy.json#/networkOperations`; generated demand never exceeds that economy-owned cap.
- Each terminal can expand east twice, from 12×8 to 14×8 to at most 16×8. Each stage adds sixteen legal floor cells and two functional fixture slots. `terminalExpansionStages` references the layout and upgrade IDs; exact effects and prices remain economy-owned.
- Each optional request pays its listed sale price once when served; stock was purchased before the run. A failed run keeps completed sale revenue and paid stock. Unsold stock remains in inventory.
- Starting Credits, stock, and inventory caps are defined in `economy.json`; Network Cycles use actual terminal inventory and do not synthesize stock.
- Challenges and free play save local medals/best scores only; no CR or TR rewards. No separate challenge seals are defined.
- The Dispatch Order allowance and Dispatch Board effect are read from `economy.json`. Remote automated terminals receive no manual orders or Queue Marshal pivot. The focus terminal retains one qualifying paused Queue Marshal pivot; resolution commits its selected policy, while interruption restores the prior policy. **Reroute** moves up to two eligible parties only when a compatible destination is predicted to improve completion time. **Priority Call** moves one eligible party to the front of its current eligible queue. Neither bypasses service order, capacity, departure requirements or accessibility. Invalid orders cost nothing.
- The next terminal unlock depends on completing the current terminal's six operations, never on a purchase or medal. Every operation must be clearable with baseline fixtures.

## Upgrade branches and effects

Trust gates, Credits, exact prices, level costs, prerequisites, numerical effects, stacking and scope are owned by `economy.json`; this prose intentionally does not repeat those values. The redesign uses four branches with 24 distinct research nodes and 36 total purchase choices. Twelve nodes have two purchased levels; each level must create a visible operational choice or measurable capability. The exact catalog must resolve in the economy schema before implementation.

| Branch | Intended decisions and consequences |
|---|---|
| Passenger Flow | Improve queues, parallel service, gate handling, accessible routes and recovery capacity; compare the affected forecast before investing. |
| Commerce | Choose stock, sales capacity, service specialization and inventory allocation; inspect net margin and boarding trade-offs. |
| Automation | Replace named repetitive routing, stock or gate responsibilities with a saved deterministic policy; keep meaningful exceptions at the focused terminal. |
| Network | Expand terminals, improve coordinated operations and increase network capability; evaluate active-cycle income and payback at current demand. |

At least four cross-branch synergies combine effects additively under economy-defined caps. Forecasts show cost, affected station, resulting capability, demand range, expected active-cycle earnings and estimated payback where measurable. Convenience and automation can be justified by replaced manual work and reliability rather than direct currency payback. Keep the 60% authored campaign clearable with baseline capabilities. Queue Rails add waiting capacity, and `flow-queue-rail-handling` can reduce service time at the adjacent provider under the economy-defined cap. The simulator must compare service completions, on-time boardings, queue wait, overflow, cutoff misses, and route/access changes with and without the rail and research; do not promise throughput unless the modeled results support it.

## Progression milestones

The campaign and post-Tinbell network loop should expose these events in earliest-authored-availability order. Exact costs, research effects, demand increments and cap values are owned by `economy.json`. The synthetic first-cycle probe records one positive result at the earliest unlock; it is not proof that every player setup will be profitable.

| Milestone | Target event |
|---|---|
| First meaningful reward | Clear `TINBELL_01`; show the first-time fare and clear transactions in the report. |
| First affordable upgrade | Before Tinbell's act ends, purchase one available throughput or service upgrade; the reference model must confirm affordability. |
| First visible efficiency improvement | Compare the next legal plan preview and resolved service/boarding results with the prior configuration; expose the actual difference. |
| First profitable recurring operation | Immediately after `TINBELL_06` commissions Tinbell, offer the first optional `regional-connection` cycle. A source-hashed synthetic campaign uses fixed starting layouts, no purchases, default Retry Assistance, and base Dispatch; its final successful Tinbell settlement yields a 258 CR / 11 TR checkpoint. That scenario yields +24 CR operating margin in Cycle 1 and +610 CR across 20 bounded repeats. It is conditional model evidence, not a player-global guarantee or a promise for other legal setups. |
| First automated responsibility | At the later `SLATE_06_QM_PIVOT` case, offer the optional Queue Marshal provider-selection demo with Queue Marshal and Information Kiosk modules. Compare `shortest_wait` and `earliest_departure` for the authored transfer party; expected mapping is `shortest_wait` → Information Kiosk and `earliest_departure` → Information Post. The case sets `requiresPivotFor60PercentClear=false`; the legal no-purchase path remains. Trust 8 is available after `SLATE_02`, but exact Credits/space affordability then is not established, and does not establish affordability for this Slate 06 demo. This is the Queue Marshal service-provider assignment example; gate assignment is separate Dispatch Board automation with a campaign-global purchased level and a per-shift budget on each running terminal (Focus or commissioned Automated). The case and player-facing result are unvalidated pending model/runtime review. |
| First terminal expansion | Open the first east wing only when both `TINBELL_06_CLEARED` and 12 Trust are met. Under the first-clear-only 60% ledger, the Trust threshold is reached at `SLATE_06` (operation 12); earned mastery Trust can meet the Trust gate earlier. This unlock condition does not establish purchase affordability, legal placement, or the value of its added slots. Install a functional service, gate, or automation fixture in those slots. |
| Midgame specialization | At Gull Market, compare Passenger Flow, Commerce, and Automation investments; test that contract choice and stock do not leave one branch dominant. |
| First network-wide investment | After Gull specialization, install a Network branch capability that affects more than one terminal and report the scope and active-cycle result. Shared Stock Planning currently requires Reputation Hold L1, Demand Forecast L1, and 24 Trust, placing its earliest first-clear opportunity after `DRIFT_06` (operation 24), not before the Gull opening. |
| Late-game automation | At Lantern Harbor, operate several established terminals with configured policies while focusing the active bottleneck. |
| Endgame objective | Complete the Coastal Service Charter using all five commissioned terminals and their accumulated layouts, upgrades, stock and automation. |

## Player journey and pacing

| Stage | Player decisions and progression |
|---|---|
| First operation | Read a small schedule, place/keep the ticket desk, preview the route, run a 90-second shift and see individual fare claims in the report. |
| Early game, Tinbell and Slate Steps | Learn ticket flow, step-free access, optional concessions, transfer service order, rain movement, queue capacity, independent kiosk throughput, queue routing and dispatch orders. Earn early Trust and choose between stock, space and service capacity. |
| Midgame, Gull Market | Unlock Parcel Pickup at `GULL_01` (campaign wave index 13), introduce its optional stock request, then compare the Parcel Locker automation option when unlocked. Handle goods in the shared inventory cap, operate two departures, and evaluate whether activating the authored, prelaid Gate B with its existing route and capacity improves party assignments. Its activation adds no blocking footprint. |
| Late game, Driftwood Quay and Lantern Harbor | Place cover against fixed exposed-cell rain penalties, preserve accessible paths, coordinate stock/queue policies across two cutoffs, and manage two gates with per-party Dispatch Board policies and limited manual interventions. Gate B remains prelaid and activates only when its fixture is installed; each party retains its departure and cutoff, and each gate enforces its own capacity. |
| Campaign completion, Lantern Harbor | Clear `LANTERN_06` at 60%; 80% silver and 95% gold remain mastery goals. This opens post-campaign modes; its high-pressure operation combines services, weather, departures, gates, policy and accessibility. |
| First network operation | After Tinbell's act, choose a contract and focus terminal; observe same-cycle settlement from Tinbell if Automated. |
| First expansion | Unlock the first east-side stage and use its two new build slots for a functional service, gate or automation fixture. |
| Midgame specialization | At Gull Market, compare Passenger Flow, Commerce and Automation investments against market-transfer demand, stock, and active-cycle earnings. |
| Late-game automation | At Lantern Harbor, operate several established terminals with saved policies while focusing the live bottleneck. |
| Endgame and post-completion | The five-cycle Coastal Service Charter uses all five persistent terminals, rotating the focus and varying contract, weather, and stock demand. All 30 campaign operations, 12 challenges and three existing bounded free-play templates remain. No prestige reset, offline progression, endless campaign generation or live-service requirement. |

The current 1× planning hypothesis for the authored campaign plus first Coastal Service Charter is about 2h45–4h15 (calculated range 2h47–4h12): 60 simulated campaign minutes plus 30 operations at 2–3 minutes of planning/reporting each, 8–12 three-minute Network Cycles including the five Charter cycles plus 1–2 minutes of planning/reporting per cycle, and a 10–20% retry allowance. This gives 152–210 minutes before retries and 167–252 minutes after. At 2×, the same assumptions yield about 2h01–3h14; at 4×, about 1h38–2h46. Display speed changes simulated time only. These are planning hypotheses, not measured play times. The former 5–8 hour optional mastery/network estimate has no specified replay, cycle or planning workload and is withdrawn until that workload is defined; the optional modes remain in scope. Typical sessions remain pause-first.

## Initial-release operation sequence

The sequence below preserves catalog IDs, names, goals and constraints. The operation data remains authoritative for exact arrivals, duration, services, cutoffs and medal objectives.

Each of the 30 campaign wave records also has a required `designContract`. It records the operation's decision/lesson and expected visible feedback, concrete layout/accessibility preflight checks, and a cause-based failure explanation with a next action. `requiredCapabilityIds` is empty for every wave: no optional purchase is required for a 60% campaign clear. `rewardRuleReference` points to the shared `campaign` rules in `economy.json`; wave records do not duplicate reward amounts or claim rules. Challenges and free-play templates do not use this campaign-wave contract.

| Act / operation | Authored decision and mechanic |
|---|---|
| I — Tinbell Pier: `TINBELL_01` First Whistle | Set a direct ticket route and predict the resulting queue. Keep one ticket desk. |
| `TINBELL_02` The 6:10 | Move ticket service while maintaining a one-cell step-free route. |
| `TINBELL_03` Market Basket | Decide whether optional family snack demand merits stock and queue time. |
| `TINBELL_04` Two Stops, One Gate | Serve transfer information before ticketing and compare the ordered service chain with commuter travel time. |
| `TINBELL_05` Rain on the Shed | Compare ticket-desk positions on the five-cell exposed crossing. The default forecast clears 6/8 people (75%), but the late family misses the 90-second cutoff by three ticks; moving the desk to `[3,1]` reaches 8/8. This teaches the silver-target placement decision without requiring cover. |
| `TINBELL_06` Last Light Practice | Combine mixed parties, an optional sale and a dispatch order only where it improves the predicted cutoff. Clear Tinbell to open Slate Steps. |
| II — Slate Steps: `SLATE_01` Narrow Walk | Route around the stepped approach and preserve access; blocked routes do not teleport. |
| `SLATE_02` Three Tickets | Compare one desk with a purchased kiosk; weigh added service against floor space and CR. |
| `SLATE_03` Desk on the Bend | Compare transfer route distance with information and ticket service waits around the turn. |
| `SLATE_04` Quiet Transfer | Use Priority Call for an eligible transfer without changing required service order. |
| `SLATE_05` A Late Pair | Choose the shorter route or earlier queue for late arrivals. No announcement mechanic exists. |
| `SLATE_06` Friday Arrival | Optionally compare `shortest_wait` with `earliest_departure` in `SLATE_06_QM_PIVOT` for its authored transfer party: `shortest_wait` assigns Information Kiosk and `earliest_departure` assigns Information Post, with Queue Marshal and Information Kiosk modules. The pivot is not required for a 60% clear; preserve the legal no-purchase path. Clear Slate Steps to open Gull Market. This is a design candidate, not validated behavior. |
| III — Gull Market: `GULL_01` Parcel Shelf | Unlock Parcel Pickup (wave index 13), allocate the first parcel stock, and keep pickup traffic away from ticketing; the Parcel Locker is an automation option when unlocked. |
| `GULL_02` Too Many Parcels | Compare parcel service time against the departure cutoff. |
| `GULL_03` Short Sale Window | Buy only matching goods and preserve shared warehouse capacity. |
| `GULL_04` The Rolling Queue | Choose service capacity and fixture placement while preserving the accessible route. |
| `GULL_05` Two Small Ferries | Compare one-gate operation with Gate B activated for parallel groups. |
| `GULL_06` Market Close | Combine stock policy, gate assignment and two departures. Clear Gull Market to open Driftwood. |
| IV — Driftwood Quay: `DRIFT_01` Crosswind | Cover the shared exposed crossing. The modeled west-lane cover removes five route ticks per party and improves the first-run result from 11/16 to 12/16. |
| `DRIFT_02` Dry Socks | Keep a two-cell step-free route while covering the crossing. The modeled second family reaches Gate A on tick 360 with two west-lane segments versus tick 365 uncovered; the result changes from 11/20 (no clear) to 13/20 (clear). Retry Assistance remains available if the player leaves the crossing uncovered. |
| `DRIFT_03` Slippery Forecast | Compare stock runner par policy with manual pre-shift transfer. |
| `DRIFT_04` Blue Hour | Compare FIFO with Priority Call to choose which waiting party the single 90-second departure can protect; the order changes queue priority, not service capacity. |
| `DRIFT_05` Shelter Line | Coordinate two cutoffs, weather exposure and shared service capacity. |
| `DRIFT_06` Storm Release | Combine cover, stock policy and optional dual-gate assignment. Clear Driftwood to open Lantern Harbor. |
| V — Lantern Harbor: `LANTERN_01` Market Transfer | Route both cutoffs through Gate A; if Gate B and Dispatch Board are installed, compare their feasible-assignment preview and correct one at-risk party. |
| `LANTERN_02` North Gate, South Gate | Choose Gate B's parallel approach or one-gate simplicity. |
| `LANTERN_03` Two Groups, Two Cutoffs | Choose Gate A for both cutoffs or activate Gate B to protect the transfer departure while separating the later group. The authored handoff remains fixed. |
| `LANTERN_04` The Long Connection | Balance concession service capacity and fixture placement against transfer travel time on the step-free route. |
| `LANTERN_05` Every Route at Once | Resolve ticket, information, parcel and boarding queues with at most four dispatch orders. |
| `LANTERN_06` The Last Ferry | Operate the peak schedule and choose an exception policy while preserving access. Clear at 60%, with 80%/95% campaign medals. |

## Authored challenges

Challenge records use the catalog's fixed layouts, arrivals, starting fixture overrides, stock, restrictions and structured objectives. All twelve records explicitly set `unlockAfterCampaign: true`. They have zero CR and TR rewards; results are local medals/best scores only.

| ID — title | Starting setup and rule | Objective |
|---|---|---|
| `one-queue-only` — One Queue Only | Lantern; 120 CR; 0/0/0 tea/snack/parcel; ticket kiosk and second market lane locked; one ticket desk. | 90% on time. |
| `no-market` — Straight to the Gate | Lantern; 120 CR; no stock or stock purchase; concession fixtures locked. | 100% on time; all required travelers board. |
| `four-move-setup` — Four Moves to Change | Lantern; 120 CR; at most four placement, move or upgrade actions. | 80% on time. |
| `clear-aisle` — Clear Aisle | Lantern; 120 CR; maintain a two-cell step-free aisle from entry to assigned gate. | 90% on time. |
| `six-crates` — Six Crates | Lantern; 120 CR; exactly 2 tea, 2 snack, 2 parcel crates; no additional stock purchase. | 80% on time and at least four optional sales. |
| `transfers-first` — Transfers First | Lantern; 120 CR; transfer information before ticketing. | 80% on time and all transfer information requests served. |
| `single-gate` — Single Gate | Lantern; 120 CR; both departures use Gate A; Gate B unavailable. | 90% on time. |
| `no-automation` — Manual Service Shift | Lantern; 120 CR; automation modules locked; basic service fixtures only. | 80% on time and use no more than two dispatch orders. |
| `open-to-wind` — Open to the Wind | Driftwood; 120 CR; coastal rain; covered walkway locked. | 80% on time. |
| `small-grant` — Small Grant | Lantern; enough starting Credits for one Ticket Kiosk; no stock; up to two setup actions for the purchase and placement; no stock or dispatch orders; other added throughput fixtures locked. | 80% on time across 24 commuters arriving in four groups, with at least 30 Credits after setup; compare one Ticket Desk against parallel service from the kiosk. |
| `family-hour` — Family Hour | Lantern; 120 CR; prioritize family parties without blocking other required service. | 85% on time and at least 40% of family people on time. |
| `clean-run` — Clean Run | Lantern; 120 CR; two departures and one-cell minimum step-free path; no blocked route. | 95% on time, 80% optional requests served, and at most two dispatch orders used. |

Catalog objective percentages and restrictions are authoritative. Medal tiers beyond the authored objective are not defined by the database and should not be assumed to award currency or seals.

## Network Operations and Coastal Service Charter

Clearing `TINBELL_06` commissions Tinbell and opens Network Operations; each terminal joins after its authored act. Start a cycle by selecting a deterministic `networkContract` and a focus terminal. Every commissioned terminal set to Automated operates during the same 180-second window using its saved legal layout, stock, upgrades, Route Reputation and policies. The focus terminal accepts normal player interventions, including one qualifying paused Queue Marshal policy pivot when installed; remote automated terminals use their saved policies and receive no manual orders or pivot. Standby terminals do not earn. Each terminal uses the shared fixed-tick routing, service, accessibility, boarding and settlement model. A reference simulator may evaluate terminals sequentially only if it preserves the simultaneous contract's inputs and outcomes; flat remote-income multipliers are invalid.

All three Network Contracts use departures at 90 and 180 seconds and existing seeded generation. Content data specifies base demand, party mix, weather, optional-request services, and route profiles. Route Reputation's qualification count, on-time threshold, level cap, per-level demand, and demand cap are read from `economy.json#/networkOperations/routeReputation/qualifyingCycles`, `economy.json#/networkOperations/routeReputation/qualificationOnTimePercent`, `economy.json#/networkOperations/routeReputation/maximumLevel`, `economy.json#/networkOperations/routeReputation/peoplePerLevel`, and `economy.json#/networkOperations/routeReputation/maximumContractPeople`; no demand is generated above that economy-owned cap. Use `freePlay.generation` for deterministic party generation. Derive the cycle seed only from the campaign seed and next committed cycle sequence: hash the canonical `LSM-NETWORK-CYCLE-V1` encoding with SHA-256, then interpret digest bytes 0–3 as uint32 little-endian. Terminal ID and contract ID are explicit generation inputs and scope IDs, not cycle-seed inputs. The cycle contract, focus, and terminal state are snapshotted until resolution. Retries reuse generated parties and transaction IDs; a resolved cycle advances the sequence. Actual on-time boardings and completed sales settle once, while paused/closed time and standby terminals earn nothing. Network cycles award no Trust.

Authored operations and bounded free play retain one-tick `coastal-rain`; only the `weather-rush` Network Contract uses two-tick `coastal-squall`. Coastal Cover reduces one tick on every weather-exposed cell; a covered walkway independently removes one more tick only within its footprint, with total delay clamped at zero.

Trust remains cumulative and non-spendable. A cleared authored wave replay pays no fare, sale, stock transaction, or first-clear CR; it may award the wave's unclaimed mastery Trust once when the replay reaches the authored 95% threshold. This recovers a missed milestone without allowing repeat-credit or Trust farming.

Each terminal expands east through two bounded stages: 12×8→14×8→16×8. Each stage adds sixteen legal floor cells and two functional fixture slots. `terminalExpansionStages` references the corresponding layout definitions and upgrade IDs; exact costs, trust prerequisites and effects are economy-owned. Expansion adds available building space but does not silently increase service throughput.

After `LANTERN_06`, the **Coastal Service Charter** runs five ordered cycle slots against the persistent campaign network. Its fixed contract, weather, stock, and focus sequence is deterministic and visible before the attempt; focus rotates through all five terminals. Every slot runs all five terminal operations with the focus player-controlled and the other four on their saved Automated policies. Standby blocks Charter start; ordinary Network Cycles retain Standby. Between slots, players may revise legal layouts, upgrades, stock allocation, and saved policies. Campaign balances, layouts, expansion, inventory, reputation, upgrades, prior settlements, and attempt history persist; no temporary copy or reset is used.

Each slot records five terminal results. Closing or interrupting an unresolved slot resumes that open slot with the same seed, cycle IDs, party IDs, and immutable generated manifest, with no settlement until resolution. Seeded party membership and person counts cannot change. A committed result is immutable, even when its score is poor; it cannot be reset, and the player completes all remaining ordered slots. There is no abandon or restart within an attempt. A new five-slot attempt becomes available only after all five slots of the current attempt resolve; its cycle IDs and sequence values are globally unique and never reused, including after completed-attempt summaries are pruned. Do not pool scores between attempts: calculate network on-time people / generated people across that attempt's 25 terminal-cycles and each terminal's pooled people across its five results; deduplicate party IDs on retries. Record the completed medal for each attempt and maintain a separate best completed medal. Resolved cycles settle ordinary fares and completed sales exactly once while preserving prior balances, assets, settlements, and the bounded attempt history.

| Charter medal | Objective |
|---|---|
| Bronze | At least 75% network-wide on time; no terminal below 60%. |
| Silver | At least 85% network-wide on time; no terminal below 75%. |
| Gold | At least 95% network-wide on time; no terminal below 85%; all accessible routes valid in every terminal result. |

## Bounded free play

Free play unlocks after the campaign, uses a temporary copy of campaign CR, inventory, unlocked fixtures and placements, and discards all mode changes on exit. It saves a best score but pays 0 CR/0 TR. It uses only these seeded authored layouts and templates:

| Template ID | Layout | Duration / departures | Party-count bands (low / standard / rush); people caps |
|---|---|---|---|
| `single_departure_small` | Tinbell 12×8 | 90s / 1 at 90s | 4–8 / 6–10 / 8–12; caps 10 / 14 / 16 |
| `two_departure_transfer` | Gull Market 12×8 | 180s / 2 at 90s, 180s | 8–12 / 12–18 / 18–24; caps 20 / 28 / 32; at least one transfer party |
| `weather_market_mix` | Driftwood 12×8 | 180s / 2 at 90s, 180s | 6–12 / 12–18 / 18–24; caps 18 / 26 / 32; at least one transfer party; coastal rain |

Generation contract `1.0.0` accepts an exact uint32 seed from 0 through 4,294,967,295. It uses xorshift32: substitute 1,831,565,813 for seed zero, then apply the 13-bit left, 17-bit right, and 5-bit left xor shifts with uint32 wrap after each step. Bounded integers use unbiased rejection-modulo sampling: for bound `b`, reject draws below `2^32 mod b`, then return `draw mod b`; intervals are inclusive. Candidate IDs are sorted ordinally before uniform selection. The full fixed generation order is in `freePlay.generation.procedure`.

Party count is uniformly sampled from the selected intensity band's inclusive range, capped by its people limit. The first configured minimum-transfer slots use the template's transfer profile. For every other slot, choose uniformly from allowed profiles that fit the people cap after reserving one person for every remaining slot. For multiple departures, the first slots are assigned one-to-one to each departure; remaining parties are uniformly assigned. In a one-departure template all parties use departure index zero. For departure `i`, arrival seconds are uniformly sampled from `[departureTime[i] - 75, departureTime[i] - 30]`, giving every generated party at least 30 seconds before cutoff.

Each party independently has a 1/2 chance of one optional request chosen uniformly from the intersection of its profile's optional services and the template's allowed services. `tea-or-snack` uniformly selects tea or snack. Requests are generated independently of inventory; a request without matching sandbox stock remains unmet and is optional to boarding. A completed sale consumes one matching sandbox crate and yields the mode's local score only. Stable party/request IDs include template, generator version, seed, intensity band and party index. Reject schedules over 32 parties or 48 people before running; do not truncate or retry the generation stream.

Objective is to maximize on-time people. Bronze/silver/gold are 60%/80%/95%. Best-score comparison uses medal rank, exact on-time fraction, mandatory services completed, optional requests served, then remaining dispatch orders, all descending; exact ties keep the previously saved record. Each record stores medal rank, on-time people and total people, completed mandatory services, served optional requests, and remaining Dispatch Orders. Save keys are template ID, generator version, intensity band and uint32 seed. Harbor Hopper checks for at least one qualifying best record per required template, across any generator seed and intensity band. No campaign operation or layout is generated or modified.

## Steam achievement catalog

Achievement IDs are stable local catalog keys. Unlocks are evaluated and saved to the offline local profile; each achievement grants 0 CR and 0 TR. Steamworks achievement integration is a future implementation task and has not been integrated or verified.

| ID | Name | Player-facing description | Exact unlock condition |
|---|---|---|---|
| `first-crossing` | First Crossing | Clear First Whistle and send the Tinbell ferry on its way. | First clear of `TINBELL_01` at its 60% on-time threshold. |
| `rain-route-restored` | Rain Route Restored | Clear Storm Release at Driftwood Quay. | Clear `DRIFT_06` at its 60% on-time threshold. |
| `evening-network` | Evening Network | Clear The Last Ferry and complete the campaign. | Clear `LANTERN_06` at its 60% on-time threshold. |
| `gold-crossing` | Gold Crossing | Earn a gold result on a campaign operation. | Earn the authored gold objective on any campaign operation. |
| `relay-bronze` | Coastal Charter: Bronze | Earn at least Bronze across the five-cycle Coastal Service Charter. | Earn at least Bronze on `coastal-service-charter`. |
| `relay-gold` | Coastal Charter: Gold | Earn Gold across the five-cycle Coastal Service Charter. | Earn Gold on `coastal-service-charter`. |
| `clean-run-complete` | Clean Run | Meet every Clean Run challenge objective. | Complete every structured objective in challenge `clean-run`. |
| `harbor-hopper` | Harbor Hopper | Earn at least Bronze in each bounded free-play template. | Earn at least 60% on-time in each of `single_departure_small`, `two_departure_transfer` and `weather_market_mix`. |

These records do not modify CR, TR, inventory or campaign progression. Platform achievement submission remains unimplemented pending Steamworks integration and platform verification.

## Design and validation boundary

The content and economy definitions are complete enough for implementation planning, not gameplay approval. A runtime must validate every operation's 60% reachability with baseline fixtures, exact-once transaction claims across failed attempts and saves, deterministic challenge restrictions, seeded free-play limits, accessible routes, and meaningful upgrade trade-offs. No playtime, balance, fun, technical stability or commercial demand claim is established by this document.
