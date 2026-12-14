# Incremental economy baseline audit — economy.v2 before redesign

**Scope:** Frozen, read-only snapshot of `economy.v2`, authored campaign content, progression rules and the pre-redesign no-purchase reference model. This report predates decision D-041 and is historical baseline evidence, not a balance report for the incremental redesign. No economy simulator was run for this report.

## Findings at a glance

- In this snapshot, the economy is a **finite 30-operation campaign**. Cleared-wave replays are practice-only; challenges, Island Relay and bounded free play award no campaign Credits or Trust. Offline progress is disabled. The pre-redesign model therefore defines no repeatable campaign-income loop after first clears. (Economy data: `campaign.completedWaveReplayPolicy`, `challengeAndFreePlayRewards`, `wave.noOfflineProgress`, `offlineProgress.enabled`; [ECONOMY_AND_BALANCING.md](ECONOMY_AND_BALANCING.md#resources-and-caps), [PROGRESSION_AND_UNLOCKS.md](../06_Progression_and_Content/PROGRESSION_AND_UNLOCKS.md#campaign-rules), lines 41–48, 145–171.)
- Verified from authored data: **489 people in 30 waves**. Under a one-attempt, minimum-whole-person 60% clear in every wave, 306 distinct first-time boarders generate 612 CR fares; 30 first-clear bonuses add 360 CR; with 120 starting CR, the finite pre-sale/pre-purchase ledger ends at **1,092 CR**. At the authored 100% first-time boarding ceiling, it is **1,458 CR**. This is deterministic ledger arithmetic, not expected player income or a purchase-strategy simulation.
- The existing artifact for the no-purchase, retry-assisted fixed-layout reference records 30/30 clears in 36 attempts, **1,278 ending CR, 39 TR, and 120 minimum CR**. Reconstructable credits are 798 fares + 360 first-clear CR + 120 start. It records no purchases, stock purchases, sales, automation or Gate B. This is one constrained model path, not a balance result for upgrades.
- The gameplay cadence is explicitly active and paused between shifts: Plan (install modules/buy or allocate stock/inspect forecasts) → Run (deterministic service with limited dispatch intervention) → Report (money, Trust, inventory and causal performance) → retry/continue. No ticks advance outside a running shift. See [GAMEPLAY_SYSTEMS.md](../04_Gameplay_Systems/GAMEPLAY_SYSTEMS.md#core-cycle-and-phases), lines 11–22.
- At the minimum-clear envelope, **all modules cannot be bought**: the authored per-terminal instance caps and terminal availability imply 7,860 CR to install every capped module (including four walkway segments at each of five terminals, Gate B at the three terminals that have it, and the one campaign-wide signal network). This is a catalog-capacity calculation; it does not assert that a player should buy everything or that the layout can fit it.
- The next repeatable-economy simulation must couple actual deterministic shift events to stock, purchase, sale, upgrade and unlock transactions. The current no-purchase model hard-codes those paths to zero.

## Verified income and claim arithmetic

### Rules from owner data

`economy.json` sets starting Credits to 120; campaign clear threshold to 60%; fare to 2 CR per previously unpaid on-time person; first-clear reward to 12 CR and 1 TR; mastery to one additional TR if the result that first clears a wave is at least 95%; Trust is cumulative and capped at 60. A previously cleared wave grants no further economy transactions. Failed attempts retain valid first-time fares and completed optional sales, but do not grant first-clear/mastery awards until earned. Credits cannot go into debt. See [economy.json](data/economy.json), lines 11–21, 38–57, and [ECONOMY_AND_BALANCING.md](ECONOMY_AND_BALANCING.md#income-and-transaction-rules), lines 21–45.

The 30 campaign waves are in five authored terminal acts, six waves each. To count individual people, sum each wave's arrival-group count multiplied by the referenced profile's `partySize` (profiles are at `content_database.json`, lines 18–105; campaign wave data begins at line 108). This calculation yields the following totals from current JSON:

| Act (source terminal ID) | Authored people | Minimum distinct on-time people at 60%, sum of per-wave ceilings | Fare CR at that floor | + first-clear CR | Cumulative CR from 120 start, before sales/spending |
|---|---:|---:|---:|---:|---:|
| Tinbell (`tinbell`) | 35 | 23 | 46 | 72 | 238 |
| Slate Steps (`slate-steps`) | 66 | 42 | 84 | 72 | 394 |
| Gull Market (`gull-market`) | 91 | 57 | 114 | 72 | 580 |
| Driftwood Quay (`driftwood-quay`) | 126 | 78 | 156 | 72 | 808 |
| Lantern Harbor (`lantern-harbor`) | 171 | 106 | 212 | 72 | 1,092 |
| **Campaign** | **489** | **306** | **612** | **360** | **1,092** |

**Calculation:** For each authored wave, `minimum people = ceil(total people × 60 / 100)`. Sum these wave-level integers; do not take 60% of the campaign total once. Fare pool = 306 × 2 = 612 CR. Clear awards = 30 × 12 = 360 CR. Final ledger = 120 + 612 + 360 = 1,092 CR. The data-derived totals match the existing `ECONOMY_AND_BALANCING.md` budget envelope and [campaign_budget_results.md](simulations/campaign_budget_results.md), lines 5–22.

At 100% first-time boarding: 489 × 2 = 978 CR fare + 360 CR clears + 120 CR opening = **1,458 CR**. Mastery Trust at 95% does not pay Credits. Under the currently authored exact-once claim scope, repeated attempts cannot farm fares for a stable person ID or sell the same request twice; sale claims and stock consumption also persist per wave/request across failure. The no-purchase artifact's 798 CR fare total corresponds to 399 unique paid people × 2 CR, despite 462 person-boardings summed across attempts; repeated attempts account for the difference and do not repay those people.

### Optional sale economics and stock boundary

| Good | Wholesale cost | Sale receipt | Gross unit margin | Availability |
|---|---:|---:|---:|---|
| Harbor Tea (`tea`) | 4 CR | 9 CR | 5 CR | Tinbell onward |
| Oat Cakes (`snack`) | 5 CR | 11 CR | 6 CR | Tinbell onward |
| Parcel Pickup (`parcel`) | 6 CR | 13 CR | 7 CR | Unlock index 13 / Gull Market, operation 1 |

Prices and unlock indices are in [economy.json](data/economy.json), lines 91–118. Starting inventory is 4 tea, 2 snack and 0 parcel (line 32). Owned stock is capped at 24 crates across warehouse and terminals; only a matching fulfilled optional request consumes a crate, and unsold stock persists. Stock Runner moves existing shared stock to a configured 0–12 par; it never places a paid order. Optional request creation is not bounded by stock, and an unavailable or expired request stays unmet. (Economy data lines 18–37, 47–57; economy prose lines 47–57.)

**Constraint:** The 5/6/7 CR margin is arithmetic from listed prices only. No campaign-wide optional-demand sales total or optimal stock policy is claimed: the no-purchase baseline skips sales, and purchase/sale path economics require event-level simulation. Stock money must be tracked as cash committed and later recovered only on fulfilled sales; counting sale receipt without wholesale cost would overstate income.

## Prices, effects, Trust gates, and fare-only equivalents

Trust unlocks definitions but is **not spent**; CR pays per installed module. Each first clear grants one TR, so absent mastery each threshold is first reachable after the same number of successful clears. An install remains optional, and no authored 60% clear requires a purchase. Thus “wave N” below means after N first clears in sequence, not a calendar date or predicted purchase. Parcel is available at 12 TR before its authored lesson at wave 13; the Regional Signal Network additionally requires the final `LANTERN_06_CLEARED` milestone. See [ECONOMY_AND_BALANCING.md](ECONOMY_AND_BALANCING.md#trust-and-capability-gates), lines 59–73, and [PROGRESSION_AND_UNLOCKS.md](../06_Progression_and_Content/PROGRESSION_AND_UNLOCKS.md#capability-unlocks-and-costs), lines 52–70.

“Fare-only people equivalent” is `ceil(module CR cost / 2 CR per person)`, ignoring the separately awarded clear bonus, optional sales, wholesale stock cost, salvage, retries and timing. It is a scale comparison, **not payback/ROI**: the upgrade does not itself necessarily generate those fares, and actual affordable timing depends on the running balance and other choices.

| Module | Cost / install | Trust / campaign milestone | Effect and cap | Fare-only people equivalent |
|---|---:|---|---|---:|
| Queue Rails | 45 CR | 0 TR; start | +2 logical waiting positions at an adjacent compatible service; 2 per terminal; consumes 1×2 footprint | 23 |
| Self-Service Ticket Kiosk | 90 CR | 3 TR; after clear 3 | Independent ticket server, 3 sec/person, 2 queue places; 1 per terminal | 45 |
| Second Market Lane | 75 CR | 6 TR; after clear 6 | Separates concession traffic into an independent line; 1 per terminal | 38 |
| Queue Marshal | 120 CR | 8 TR; after clear 8 | Deterministic Shortest Wait / Earliest Departure / Step-Free First policy; 1 per terminal | 60 |
| Information Kiosk | 110 CR | 8 TR; after clear 8 | Independent information service, 2 sec/person; 1 per terminal | 55 |
| Parcel Locker | 125 CR | 12 TR; before wave 13 | Automatic parcel pickup, 4 sec/person, 4 queue slots; 1 per terminal | 63 |
| Covered Walkway | 140 CR per segment | 14 TR; after clear 14 | Removes an extra 0.25-second walk tick per exposed cell covered; up to 4 segments per terminal | 70 per segment |
| Second Boarding Gate | 180 CR | 14 TR; after clear 14 | Gate B separate FIFO/capacity up to 24 people per departure; only pre-authored at Gull, Driftwood, Lantern; 1 per terminal | 90 |
| Stock Runner | 100 CR | 18 TR; after clear 18 | Transfers available shared stock to configured per-good par; 1 per terminal | 50 |
| Dispatch Board | 150 CR | 22 TR; after clear 22 | Auto-assigns eligible parties to feasible gate; raises manual orders from 2 to 4; 1 per terminal | 75 |
| Regional Signal Network | 220 CR | 40 TR **and** final campaign clear | Forecasts optional-stock demand across remaining Relay stops; recommendation only; 1 per campaign | 110 |

Data values and effect definitions: [economy.json](data/economy.json), lines 120–163 and 238–398. Human-readable costs/effects and availability constraints: [ECONOMY_AND_BALANCING.md](ECONOMY_AND_BALANCING.md#upgrade-costs-and-effects), lines 77–95; progression entries at [PROGRESSION_AND_UNLOCKS.md](../06_Progression_and_Content/PROGRESSION_AND_UNLOCKS.md#capability-unlocks-and-costs), lines 52–70.

For context, installing each available module at every permitted instance cap would total: 5 × (90 CR Queue Rails + 90 ticket kiosk + 75 market lane + 120 Queue Marshal + 110 information kiosk + 125 parcel locker + 560 for four walkway segments + 100 Stock Runner + 150 Dispatch Board) + 3 × 180 Gate B + 220 one-time regional network = **7,860 CR**. This multiplies per-terminal caps across the five terminals, allows Gate B only at its three authored terminals, and counts the network once. It is a catalogue-capacity ceiling, not a sensible recommended build; exact geometric coexistence and player ability to earn that sum are not established. The 1,092-CR clear-floor ledger cannot buy this set; even the 1,458-CR 100%-fare envelope is below it. A repeatable economy design must specify whether purchases are local per terminal, persistent, refundable, or constrained by recurring investment choices before using this figure as a target.

## Existing no-purchase simulator: what it verifies and omits

The actual current path is [no_purchase_campaign_simulator.py](simulations/no_purchase_campaign_simulator.py). Its `simulate_campaign` and `simulate_campaign_with_retry_assistance` functions (lines 1095–1179 and 1413–1527) simulate authored fixed layouts and retry cutoffs, but deliberately set purchases, stock purchases, optional service completions and sale Credits to zero (lines 1088–1091, 1474–1478, 1499–1507). `build_report` (lines 1610–1720) assembles that model plus diagnostics; executing `main` (lines 1728 onward) would run it and write the generated JSON.

I did **not** execute it. The project idle gate was above threshold during this audit: the sampled host reported 68.3% aggregate CPU and up to 81% GPU engine utilization. The existing generated artifact [no_purchase_campaign_results.json](https://github.com/TomasHusivarga/last-stop-market-design/blob/main/design/PUBLIC_RESEARCH_REFERENCES.md) reports 30 operations resolved out of 30, 36 attempts, 1,278 ending CR, 39 TR, and 120 minimum available CR (campaign object); its scenario has 0 module purchases, 0 stock purchases, 0 sales and no Gate B. The current simulation-plan prose reports the same path and explicitly limits it to a fixed-layout, no-purchase reference, not full purchase balance or player experience ([SIMULATION_AND_AUTOMATION.md](https://github.com/TomasHusivarga/last-stop-market-design/blob/main/design/PUBLIC_RESEARCH_REFERENCES.md), lines 83–91). The artifact SHA-256 values match the current content database, economy JSON and simulator source, so this existing result corresponds to the files inspected here.

The 1,278 CR result differs from the one-attempt minimum-clear ledger of 1,092 CR because the former is a particular retry-assisted path with 36 attempts and 399 unique fare-paying people (798 CR) while the latter assumes only the minimum required 306 paid boarders and exactly one attempt per wave. It is not evidence that retries are a repeatable earning strategy: person IDs are paid once and cleared-wave practice earns nothing.

## Required outputs for a redesigned repeatable-economy simulation

The simulation plan already requires a campaign economy runner driven by actual modeled shift events, not analyst-entered clear percentages. For each tested scenario and every decision/shift boundary, emit at least:

1. **Scenario provenance:** simulator version, content/economy hashes and value snapshot, initial campaign/save state, retry-assistance settings, policy/plan/command trace, deterministic seed only for modes that use one, and result/event hashes.
2. **Per-event and per-shift transactions:** Credits and stock before/after each planning action and shift; fare, first-clear, mastery, stock purchase, sale, salvage and refund amounts; stable transaction/person/request IDs; rejected/duplicate transaction attempts; debt/cap enforcement.
3. **Progression:** cumulative Trust, exact first-clear/mastery claims, unlock/milestone state and wave when each became available; purchase time, cost, terminal, instance counts, effect and the alternate legal purchase options available then.
4. **Operations and service outcomes:** on-time people/parties, total people/parties, mandatory service completion, missed/late departures, optional requests generated/served/unserved by good, retry/failure/abandonment counts and recovery assists; wave/operation clear thresholds and unmet objectives.
5. **Investment payback and tradeoffs:** purchase-time balance, minimum balance, time/active shifts to affordability and recovery, effective cost after salvage, cumulative income/sinks, throughput and service-time change with/without each module, footprint/access opportunity cost, dominant-choice frequency, and viable alternative builds. Mark whether an apparent payback comes from fare, clear bonus, stock margin, or avoided failure; do not treat them as interchangeable.
6. **Automation and attention:** utilization, transfers, service throughput, policies/contenders, over-capacity and idle time, manual interventions/orders, dispatch forecast changes, unused/invalid commands, and player attention tasks replaced/introduced as measurable model events. Any subjective quality remains outside simulation evidence.
7. **Inventory and caps:** opening/ending stock by good and location; orders/cash spent, transfers, sales/consumption, retained/expired/wasted stock; shared and per-location caps, cap hits and unmet demand while preserving stock conservation.
8. **Repeatability and long-run state:** run/shift index, currency earned/spent per active wave and per repeated scenario, marginal reward curve, upgrade availability and remaining useful sinks, balance saturation/cap hits, replay transaction policy, end-state and next actionable goals. Verify that only active simulated cycles generate any new progression if offline progress remains disabled.
9. **Sensitivity and robustness:** same authored workload and command policies while varying one approved variable (starting CR, fare, clear reward, prices/effects, stock margin, demand, retries/assistance, automation, dispatch capacity); report changes in minimum balance, first purchase timing, reachability, missed objectives, shift duration, unused choices, dominant/mandatory upgrades, and transaction/cap violations.

These outputs align with [SIMULATION_AND_AUTOMATION.md](https://github.com/TomasHusivarga/last-stop-market-design/blob/main/design/PUBLIC_RESEARCH_REFERENCES.md), lines 59–81 and its balance method, lines 103–129. The current simulator's campaign totals (`operationsResolved`, `progressionComplete`, `minimumAvailableCredits`, `endingCredits`, `endingTrust`, `totalAttempts`) are at source lines 1518–1527, but do not substitute for the transaction, purchase, stock, upgrade-effect, or repeatability metrics above.

## Evidence boundary

Verified here: owner-data constants, authored person totals, exact finite ledger arithmetic, module prices/effects/gates, existing generated no-purchase artifact values, and the fact that its model excludes purchases and optional sales. Assumptions: one-attempt threshold envelope; per-terminal multiplication used for the all-caps catalogue calculation; fare-only person equivalents. Not established: affordability under real play, profit/payback of a module, typical purchase cadence, stock demand/sales, optimal build, strategic diversity, whether any module is dominant, whether progression stays meaningful after the campaign, or player enjoyment. No design change is proposed by this audit.
