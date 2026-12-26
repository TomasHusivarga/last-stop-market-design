# Player Journey — Full-Game Design

## First launch on the river

Start with the [Tinbell site and included equipment](../REALTIME_RIVER.md#building-a-dock). Choose where to place the ticket desk and Information. Preview the service fronts, queue and clear walk to the ferry. Cancel freely, try another position or request a suggestion. Show any missing essentials and blocked paths before opening. Keep room for the included shops even at zero credits.

Open explicitly. Call the first waiting commuter, see them board and follow the ferry to transfer. Hiring is optional. When an item sells, show the earning at its stall and separate simultaneous spending near the wallet. Return from Build to an unobstructed pier. Continue an existing save with its layout intact.

Use offerings to buy another site. Keep Tinbell running while planning the new dock. Its own arrivals begin when the player opens it. The first paid transfer counts toward progression. See [running harbor saves](../11_Technical_Architecture/SAVE_SYSTEM.md#restoring-construction).

## Historical campaign reference

The timed onboarding below is superseded by D-060.

**Status:** Provisional journey aligned to economy v3 and content bundle v2. The campaign, contract, and Charter durations and emotional outcomes remain design hypotheses; no player study or duration measurement has occurred.

## First launch and onboarding

The opening image shows a quiet coast and one lit route to Tinbell Pier. It establishes the small-to-regional growth fantasy in a few seconds. The player chooses **New Campaign**, a campaign slot, or settings from the main menu. The main menu also offers Continue, Credits, and Quit. A new campaign starts with 120 CR, 0 TR, four Harbor Tea crates, two Oat Cakes crates, no parcels, and no paid upgrades.

No wall-clock tutorial runs. A short briefing presents the first 90-second shift, three commuter parties, one ticket desk, Gate A, the 60% clear rule, and the route preview. The player can inspect a party and move or keep the desk before starting. The first run is deterministic at 1× by default; pause and 1×/2×/4×/8× speed are available immediately. The first result reports exact on-time people and shows what the largest delay came from.

## First seconds and first two hours

All minute marks below are intended teaching beats, not a measured schedule. The authored campaign schedules contain 60 simulated minutes at 1×; this is simulation time, not wall-clock completion time. The 1× campaign plus first Coastal Service Charter has an estimated wall-clock range of about 2h45–4h15 (167–252 minutes modeled; 2h47–4h12 calculated), as a planning hypothesis only. It assumes 30 operations with 2–3 minutes of planning/reporting each, 8–12 three-minute Network Cycles including the five Charter cycles with 1–2 minutes of planning/reporting each, and a 10–20% retry allowance. These assumptions have not been measured. Optional mastery/network duration is unestimated.

### First 5 seconds

- **Available actions:** Read the title, see the coast and the single open ferry connection, choose New Campaign or Continue.
- **Objective and discovery:** Understand that this is a network-growth management game, not a free-build city or an idle timer.
- **Resources/mechanics:** No resource choice yet; the opening route node is the only active location.
- **Decision and challenge:** New Campaign starts a clean slot; Continue returns to the last stable between-shift checkpoint.
- **Reward frequency and emotion:** No reward; establish curiosity and a calm sense of place.
- **Reason to continue:** Open the briefing to find out what makes the first crossing fail or succeed.

### First 30 seconds

- **Available actions:** Select a slot, adjust readable settings if needed, and begin the opening operation.
- **Objective and discovery:** Meet the operator role and learn the single immediate goal: board enough of the scheduled people on time.
- **Resources/mechanics:** The briefing displays 120 CR, 0 TR, inventory and the operation's arrival/departure schedule.
- **Decision and challenge:** Decide whether to inspect the timetable, party needs, layout, and access route before changing anything.
- **Reward frequency and emotion:** No campaign reward before a run; orientation should feel quick and inviting.
- **Reason to continue:** The plan view exposes a concrete layout decision without a setup timer.

### First minute

- **Available actions:** Select the ticket desk, inspect its footprint/access, preview a route to Gate A, and place or keep the desk.
- **Objective and discovery:** Understand how a fixed timetable turns space and service capacity into a boarding result.
- **Resources/mechanics:** Still 120 CR and 0 TR; no paid item is required. The opening shift uses three commuter parties and a 90-second simulated duration.
- **Decision and challenge:** Move the desk closer to the path or retain a layout with more direct gate space.
- **Reward frequency and emotion:** Immediate route/placement feedback; the player should feel in control of the first experiment.
- **Reason to continue:** Start the shift to see whether the predicted service wait appears.

### First 5 minutes

- **Available actions:** Run, pause, inspect a party, compare the live route with the briefing, and review the result.
- **Objective and discovery:** Complete TINBELL_01 with a clear result and learn that campaign income is earned through resolved shifts.
- **Resources/mechanics:** On a 60%-clear example, two of three people board; that earns 4 CR in fares, 12 CR and 1 TR for the first clear. The 120 CR opening balance becomes 136 CR before purchases.
- **Decision and challenge:** Compare the first available Passenger Flow or Commerce research with saving Credits. The selected purchase uses its current price/effect from `economy.json` v3. Queue Rails add waiting capacity; the later `flow-queue-rail-handling` research can reduce service time at an adjacent provider, but its effect on actual throughput remains to be validated in the model.
- **Reward frequency and emotion:** A first-clear reward follows the first operation; the player sees an exact ledger and one next-step suggestion.
- **Reason to continue:** The next operation asks the player to preserve a step-free route while making a layout change.

### First 15 minutes

- **Available actions:** Plan TINBELL_02, maintain the access path, use the same live controls, retry after a miss, and compare the after-action report.
- **Objective and discovery:** Learn that accessibility is enforced geometry and service reachability, not descriptive flavor.
- **Resources/mechanics:** Each previously unpaid on-time traveler earns the economy-defined fare, including on a normally resolved failed attempt. First-clear and mastery rewards use their economy-defined claims. A cleared-wave replay can recover unclaimed mastery Trust once, without replay fares, sales or stock transactions.
- **Decision and challenge:** Preserve route space while placing service fixtures; optional concessions cannot replace the main boarding objective.
- **Reward frequency and emotion:** The 60% clear rule is forgiving enough to make learning safe, but missed people still have a named cause.
- **Reason to continue:** TINBELL_03 introduces the first optional market request and asks whether its time and space are worthwhile.

### First 30 minutes

- **Available actions:** Handle TINBELL_03–04, buy a kiosk or queue capacity if unlocked, stock optional goods, and prepare two Dispatch Orders.
- **Objective and discovery:** Understand that an optional snack request can earn margin but must not gate campaign completion; transfers use information before tickets.
- **Resources/mechanics:** The current v3 Trust gates show the Ticket Kiosk at 3 TR; Queue Marshal and Information Kiosk at 8 TR; Parcel Locker at 12 TR; Covered Walkway and Second Gate at 14 TR; Stock Runner at 18 TR; and Dispatch Board at 22 TR. Purchase prices and numerical effects remain in `economy.json`; the journey displays the current catalog forecast rather than hardcoding a second price table.
- **Decision and challenge:** Spend Credits on an independent queue now or retain them for later service, stock, and upgrades. A planned Reroute or Priority Call is used only when legal and forecast to help.
- **Reward frequency and emotion:** A clear/reinvestment choice follows each resolved operation; the player should feel a visible return for improving service.
- **Reason to continue:** Tinbell adds a real rain forecast and the sixth shift combines earlier rules with dispatch. Clearing `TINBELL_06` commissions Tinbell for repeatable Network Cycles.

### First hour

- **Available actions:** Finish Tinbell's six authored operations, adjust fixtures and stock between shifts, preview rain delay, and open the next route.
- **Objective and discovery:** Build a dependable first pier. Learn that rain adds one movement tick per exposed cell and a covered segment cancels that tick only on its occupied cells.
- **Resources/mechanics:** Six operations grant up to six first-clear TR plus any earned one-time mastery; fares and first-clear Credits depend on actual resolved people.
- **Decision and challenge:** Choose between space, service capacity, optional stock, and a weather route; there is no one required upgrade path.
- **Reward frequency and emotion:** Each clear gives immediate feedback; terminal completion reveals Slate Steps and a second map node.
- **Reason to continue:** The new hall changes route geometry while preserving its authored base footprint and core controls. Tinbell remains available for active network production when its policy is Automated.

### First two hours

- **Available actions:** Work through Slate Steps, buy capacity/policy modules, set Queue Marshal's policy, then enter Gull Market when Slate is cleared.
- **Objective and discovery:** Resolve competing service demand, prioritize departures, and learn that automation follows explicit rules but does not repair a poor plan.
- **Resources/mechanics:** The campaign continues to award one base TR per first clear. Queue Marshal unlocks at 8 TR; parcel goods appear at operation 13 and the Parcel Locker unlocks at 12 TR. Stock Runner unlocks at 18 TR. Current purchase prices and numerical effects are displayed from economy v3 rather than duplicated here.
- **Decision and challenge:** When the campaign reaches the current v3 Queue Marshal gate and it is installed, compare Earliest Departure, Shortest Wait, and Step-Free First on eligible parties. Use one qualifying free paused pivot only when the forecast shows a changed future assignment; a resolved operation commits the selected policy and interruption restores the prior policy. Select stock against the current terminal and warehouse forecast.
- **Reward frequency and emotion:** Clear rewards continue operation by operation; new capabilities are purchased only when the player sees an operational reason.
- **Reason to continue:** Gull Market introduces three goods, a shared inventory cap that Commerce research can expand, optional parcel service, and two departure cutoffs.

| Stage | Available actions and objective | New mechanics and resources | Key decision and challenge | Reward rhythm and emotional payoff |
|---|---|---|---|---|
| **Early game — Tinbell Pier, 1–6** | Place/inspect services, route parties, resolve ticket flow and reach six authored clears. | The first clearance pays its fare and clear transactions. The first productive Passenger Flow or Commerce research is available from the v3 economy catalog; no purchase is required for a campaign clear. | Preserve access, compare ticket throughput and concession value, and keep enough Credits for a capability that changes later service. | First clear transaction and report; pride in opening Slate Steps and commissioning Tinbell for Network Operations. |
| **Early-mid — Slate Steps, 7–12** | Use the stepped approach, compare service throughput, configure policy, and open Gull Market. | Economy v3 unlocks the Ticket Kiosk at its listed Trust gate and Queue Marshal/Information Kiosk at their listed gates. First expansion becomes available after its campaign milestone and Trust prerequisite. | Use the one qualifying paused Queue Marshal pivot on the authored focus shift only when a forecasted future assignment changes. | A first visible service improvement should be confirmed by preview and result, not inferred from purchase text. |
| **Midgame — Gull Market, 13–18** | Allocate stock, route parcel pickup, separate service traffic, and resolve two departures. | Parcel Locker, Second Gate, and Stock Runner unlock at their current v3 Trust gates. Contract choices include `market-transfer`; Route Reputation grows only after the economy-defined count of Network Cycles meets its on-time threshold. Each gained level adds demand according to the economy-owned increment and cap. | Compare commerce, throughput, and automation against actual net stock margin and active-cycle income; rotate automated terminals into production as they are commissioned. | Fares and actual sales can fund reinvestment; a third route adds operational complexity. |
| **Late-mid — Driftwood Quay, 19–24** | Plan around forecast rain, protect a step-free route, configure stock policy and dual-gate operation. | Covered Walkway and Second Gate are available at their v3 gates; the second east-wing expansion becomes available only after its prerequisites. Demand growth remains capped by the economy contract. | Invest in cover, capacity, or expansion without closing accessible paths; validate that poor results do not trap the terminal at unaffordable demand. | Each shift combines systems; the fourth route raises network coordination demands. |
| **Late game — Lantern Harbor, 25–30** | Coordinate stock, services, cutoffs, gate assignment, automation, and forecasted exceptions. | Dispatch Board unlocks under its economy v3 gate. The terminal joins Network Cycles after its authored act is cleared. | The focus terminal retains player interventions and its qualifying paused Queue Marshal pivot; remote Automated terminals use saved policies and receive no manual orders or pivot. | Clear `LANTERN_06`, finish the authored campaign, and prepare the accumulated network for its Charter. |
| **Network Operations — after `TINBELL_06`** | Choose `regional-connection`, `market-transfer`, or `weather-rush` and a focus terminal. | The focused terminal and each commissioned Automated terminal run during the same 180-second cycle with departures at 90 and 180 seconds. Standby and paused/closed time earn nothing. | Compare actual terminal outcomes, income, inventory, bottlenecks, and automation. Demand is contract base plus economy-owned Route Reputation growth, capped by economy v3. | Repeatable income comes from actual on-time passengers and completed sales; cycles award no Trust and retries cannot duplicate claims. |
| **Terminal growth and specialization** | Expand a terminal east through the authored stage layouts and fill added slots with functional fixtures. | The first expansion uses `east-wing-expansion` after the authored milestone and 12 TR; the second uses `second-east-wing-expansion` after its prerequisite and 24 TR. Both preserve the authored base-to-expanded route profiles; research offers four branches and additive synergies. | Decide whether expansion adds useful build space and whether Passenger Flow, Commerce, Automation, or Network research produces the best current cycle value. | Growth is visible in the playable hall and changes operational capacity only through installed effects. |
| **Endgame — Coastal Service Charter** | Run five ordered network cycles and rotate focus across all five commissioned terminals. | The deterministic five-slot contract/weather/stock and focus sequence is shown before starting. Each slot runs all five terminals: operate its focus directly and run the other four with saved Automated policies. Standby blocks Charter start; ordinary Network Cycles still allow Standby. Campaign balances, assets, settlements, and bounded attempt history persist. | Make layout, upgrade, stock, and saved-policy choices between slots. Closing/interruption resumes the open slot with its seeded manifest and IDs and no settlement. A poor committed result cannot be reset; complete the remaining slots. No mid-attempt abandon/restart. | Only after all five slots resolve can a fresh five-slot attempt begin. Cycle IDs and sequence values are globally unique and never reused, even after old summaries are pruned. Earn an attempt-local medal and preserve a separate best completed medal; scores from separate attempts never mix. |
| **Post-completion** | Select one of 12 challenges, one of three existing seeded free-play templates, a Network Cycle, or a cleared authored operation in practice. | Challenge/free-play counts and definitions remain unchanged; Network Cycles are the repeatable earning mode. | Choose a fixed restriction, bounded seeded scenario, or contract and compare results with the same deterministic inputs. | Self-directed mastery; no prestige reset, offline income, daily pressure, or endless inflation. |

**Duration hypothesis:** The authored campaign contains 60 simulated minutes at 1×. The 1× campaign plus first Coastal Service Charter is estimated at about 2h45–4h15 wall-clock time (167–252 minutes modeled; 2h47–4h12 calculated), based on the stated planning/reporting and retry assumptions above. This is a planning hypothesis, not measured playtime or observed player behavior. Optional mastery/network duration is unestimated.

## Representative sessions

### Opening session

1. Read the next Tinbell arrivals and service path.
2. Keep the ticket desk or move it and inspect the route preview.
3. Start the 90-second deterministic shift; pause or inspect parties as needed.
4. Review the exact boardings, fare, first-clear grant, and missed-person cause.
5. Spend or save Credits for a fixture that changes the next queue.

### Midgame stock session

1. Read Gull Market's two-cutoff schedule and passenger requests.
2. Choose a purchase mix within the shared stock capacity, then consider Commerce research if the current cap constrains the plan.
3. Set per-good par if Stock Runner is unlocked, then inspect the transfer preview.
4. Decide whether to install the parcel locker or protect ticket and gate approaches.
5. Resolve the shift and compare paid goods, completed requests, unsold stock, and boardings.

### Late-game intervention session

1. Inspect Lantern Harbor's two departures, two gates, and policy forecast.
2. Set Queue Marshal and Dispatch Board policies; prepare the Dispatch Order allowance defined by economy v3.
3. Run at the selected speed, watch automatic assignments, and pause at the predicted handoff conflict.
4. Compare the alternate Queue Marshal policy preview; if it changes a forecasted future assignment, issue the free once-per-operation pivot while paused. For Network Cycles, this applies only at the focus terminal; remote automated stations use saved policies.
5. Use Reroute only if its compatible target improves completion time; use Priority Call only for an eligible party in its current queue.
6. Review the pivot, intervention log, and whether Gate B changed the result.

### Network-cycle session

1. Select one of the three deterministic network contracts and choose a commissioned focus terminal.
2. Before starting, review the saved legal plans, inventory, automation status, reputation demand and bottleneck across terminals.
3. Set remote terminals to Automated or Standby; the focused terminal remains directly controllable, while remote stations receive no manual orders or policy pivot. Standby is allowed for ordinary Network Cycles.
4. Start the active 180-second cycle with departures at 90 and 180 seconds. Inspect the focus terminal, pause to evaluate a qualifying Queue Marshal pivot, and resume when ready.
5. Review each terminal's actual boardings, sales, stock use, income and reputation result. Confirm that failed-cycle retry IDs and claims cannot pay twice.

### Endgame session

1. Review the fixed five-slot Coastal Service Charter schedule, then start with the persistent campaign network.
2. Confirm the current focus terminal; require saved Automated policies on the other four terminals. Any Standby terminal blocks Charter start.
3. Resolve each published contract, weather, and stock profile; between slots, revise legal layouts, upgrades, stock allocation, or saved policies before rotating focus.
4. Review pooled unique-person scores within the current attempt across all 25 terminal-cycles and each terminal's five results. Party membership and person counts are fixed by the seeded manifest; retries deduplicate stable party IDs.
5. Closing or interruption resumes the open slot with its original seed, IDs, and manifest and no settlement. A poor committed result cannot be reset; complete the remaining ordered slots, with no abandon/restart mid-attempt. Once all five slots resolve, a fresh five-slot attempt can begin with globally unique cycle IDs that are never reused, including after old summaries are pruned. Each attempt keeps its medal and results, while a separate best completed medal is updated. Prior balances, assets, settlements, and the bounded attempt history remain intact.

## Menus, persistence, and controls

The main menu offers New Campaign, Continue, Settings, Credits, and Quit. The campaign screen selects one of three slots and shows last-save time, completed operations, balances, and corruption/recovery status. The settings screen provides display, audio, interface scale, text scale, accessibility cues, reduced motion, controller remapping, and retry-assist choice. The in-shift pause panel has Resume, Restart Operation, and Return to Main Menu; abandoning a run discards its provisional events and reloads the committed pre-shift checkpoint.

Mouse/keyboard and controller mappings, focus behavior, pause/speed controls, menus, save flow, and empty/error/disabled states are specified in [UI/UX Design](../08_UI_UX/UI_UX_DESIGN.md). The save format commits only stable between-shift state. There is no active-shift reward settlement until a run resolves.

## Player-validation slice and continuation test

TINBELL_01–04 are the first-play slice: ticketing, access, optional concession, and service order. It is not the complete content scope and does not replace a representative midgame automation shift, Lantern dual-gate operation, save/retry test, or Coastal Service Charter evaluation before production readiness.

The full-game loop gives players choices during planning and a limited live shift or focused Network Cycle: pause to compare a forecasted policy pivot, choose whether to apply it, then observe the resulting assignment and report. This is a design direction, not a validated engagement result. If players still mainly wait for reports or cannot connect a command to its consequence, revise the forecast, feedback, or shift pacing. No enjoyment claim is established without playtests. Network-cycle profitability, Route Reputation pacing, expansion usefulness, and research value remain hypotheses until the revised simulator and human playtests verify them. Authored campaign simulation totals 60 minutes at 1×; campaign plus first Charter wall-clock completion is estimated at about 2h45–4h15 as a planning hypothesis (167–252 modeled minutes; 2h47–4h12 calculated), not observed behavior. Optional mastery/network duration is unestimated.

See [Progression and Unlocks](../06_Progression_and_Content/PROGRESSION_AND_UNLOCKS.md), [Gameplay Systems](../04_Gameplay_Systems/GAMEPLAY_SYSTEMS.md), and the [QA Plan](../14_Quality_Assurance/QA_AND_TESTING_PLAN.md) for owner rules and acceptance checks.
