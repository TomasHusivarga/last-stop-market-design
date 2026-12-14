# Milestone Purchase Pacing Ledger

**Evidence class:** conditional campaign cash arithmetic built from the authored wave order and the existing 60% campaign settlement method. It assumes minimum whole-person boarding needed for each 60% clear, with no route, queue, or player behavior, and no purchase effect on service or outcomes. These balances are not typical player results or proof of value.

The ledger starts at 120 CR and 0 TR. Each clear earns 2 CR per boarded person, 12 CR, and 1 TR. No mastery bonus, retries, concession sales, stock orders, other purchases, or effects from purchases are modeled.

Three cash ledgers are shown: no purchase; `early_commerce`, which buys Queue Rails (75 CR) after TINBELL_01 and Ticket Kiosk (90 CR) after TINBELL_03; and `automation_first` (the automation-first branch), which buys Service Tempo L1 (70 CR, Trust 0) after TINBELL_01 and defers Queue Rails and Ticket Kiosk. Both illustrative branches attempt Queue Marshal (120 CR), Information Kiosk (110 CR), then East Wing Expansion (320 CR) after SLATE_06 if gates and Credits allow. An unaffordable purchase remains unbought and shows its deficit. These are conditional cash sensitivities, not recommendations.

The authored sequence contains 5 terminals and 30 campaign operations. Network milestone balances are snapshots after their anchor operation, before network-cycle revenue.

## Ten milestones in authored availability order

| # | Milestone ID | Earliest authored event | Gate / prerequisite | Representative eligible purchase | No purchase (CR / TR) | `early_commerce` (CR / TR) | `automation_first` (CR / TR) |
|---:|---|---|---|---|---:|---:|---:|
| 1 | `first_meaningful_reward` | First 60% campaign clear; show fare and first-clear rewards. `TINBELL_01` (operation 1) | TINBELL_01_CLEARED at the 60% on-time threshold. | Queue Rails (75 CR, Trust 0, per-terminal fixture) | 136 / 1 | 61 / 1 | 66 / 1 |
| 2 | `first_affordable_upgrade` | Queue Rails is the earliest example purchase after the first clear. `TINBELL_01` (operation 1) | TINBELL_01 first clear; Queue Rails has a Trust 0 gate. | Queue Rails (75 CR, Trust 0, per-terminal fixture) | 136 / 1 | 61 / 1 | 66 / 1 |
| 3 | `first_visible_efficiency_improvement` | Use TINBELL_02 as the earliest next-operation comparison point after a TINBELL_01 purchase. `TINBELL_02` (operation 2) | A legal before-and-after plan and resolved result are required; this ledger does not establish an effect. | Service Tempo L1 (70 CR, Trust 0, per_terminal) | 154 / 2 | 79 / 2 | 84 / 2 |
| 4 | `first_profitable_recurring_operation` | Earliest optional Network Cycle immediately after Tinbell is commissioned. `TINBELL_06` (operation 6); Cycle 1 after TINBELL_06; fixed-layout, no-purchase, default Retry Assistance/base Dispatch checkpoint 258 CR / 11 TR, Cycle 1 +24 CR (+610 CR over 20 bounded repeats; not a player-global guarantee) | Network Operations unlocks after TINBELL_06_CLEARED and requires no purchase; the cycle report is one synthetic scenario, not a player-global guarantee. | No purchase fee defined for starting a Network Cycle. | 238 / 6 | 73 / 6 | 168 / 6 |
| 5 | `first_automated_responsibility` | Later optional Queue Marshal provider-selection demo at SLATE_06_QM_PIVOT. `SLATE_06` (operation 12) | Queue Marshal and Information Kiosk each require 8 Trust; the pivot is not required for a 60% clear. | Queue Marshal (120 CR, Trust 8, per-terminal fixture); Information Kiosk (110 CR, Trust 8, per-terminal fixture); package total 230 CR, highest Trust gate 8 | 394 / 12 | 109 / 12 | 94 / 12 |
| 6 | `first_terminal_expansion` | The first-clear-only 60% ledger reaches 12 Trust at SLATE_06; earlier mastery can meet the Trust gate sooner. `SLATE_06` (operation 12) | East Wing Expansion requires TINBELL_06_CLEARED and 12 Trust. | East Wing Expansion L1 (320 CR, Trust 12 + TINBELL_06_CLEARED, per_terminal); Self-Service Ticket Kiosk (90 CR, Trust 3, per-terminal fixture); package total 410 CR, highest Trust gate 12<br>Expansion alone costs 320 CR; the expansion plus a new 90 CR Ticket Kiosk costs 410 CR. | 394 / 12 | 109 / 12 | 94 / 12 |
| 7 | `midgame_specialization` | Compare Passenger Flow, Commerce, and Automation choices at the start of Gull Market. `GULL_01` (operation 13) | GULL_01 is campaign operation 13; the example nodes have no campaign-wave prerequisite. | Service Tempo L1 (70 CR, Trust 0, per_terminal)<br>Concession Throughput L1 (65 CR, Trust 0, per_terminal)<br>Gate Assignment Autopilot L1 (65 CR, Trust 3, campaign_global) | 422 / 13 | 137 / 13 | 122 / 13 |
| 8 | `first_network_wide_investment` | Earliest first-clear point for the Shared Stock Planning chain to affect multiple automated terminals. `DRIFT_06` (operation 24) | Shared Stock Planning requires 24 Trust and Demand Forecast Horizon L1; that node requires Reputation Hold L1. | Reputation Hold L1 (75 CR, Trust 12, per_terminal); Demand Forecast Horizon L1 (70 CR, Trust 18, per_terminal); Shared Stock Planning L1 (95 CR, Trust 24, campaign_global); Stock Runner ×2 (200 CR, Trust 18, per-terminal fixture); package total 440 CR, highest Trust gate 24 | 808 / 24 | 523 / 24 | 508 / 24 |
| 9 | `late_game_automation` | Operate Lantern Harbor with configured policies while focusing the active bottleneck. `LANTERN_01` (operation 25) | Gate Assignment requires 3 Trust; Dispatch Board requires 22 Trust; a valid saved policy is required. | Gate Assignment Autopilot L1 (65 CR, Trust 3, campaign_global); Dispatch Board (150 CR, Trust 22, per-terminal fixture); Second Boarding Gate (180 CR, Trust 14, per-terminal fixture); package total 395 CR, highest Trust gate 22 | 848 / 25 | 563 / 25 | 548 / 25 |
| 10 | `endgame_objective` | Reach the Coastal Service Charter entry after all five terminals are commissioned; complete its five cycles. `LANTERN_06` (operation 30); Coastal Service Charter: 5 cycles | LANTERN_06_CLEARED and all five commissioned terminals; Charter adds no Credits or Trust. | Reputation Hold L1 (75 CR, Trust 12, per_terminal); Demand Forecast Horizon L1 (70 CR, Trust 18, per_terminal); Shared Stock Planning L1 (95 CR, Trust 24, campaign_global); Charter Readiness L1 (155 CR, Trust 30, campaign_global); package total 395 CR, highest Trust gate 30 | 1092 / 30 | 807 / 30 | 792 / 30 |

The corrected authored availability order places midgame specialization at GULL_01 (operation 13) before the first campaign-global network investment after DRIFT_06 (operation 24). Shared Stock Planning requires 24 Trust plus Demand Forecast Horizon L1, which itself requires Reputation Hold L1.

## Operation-by-operation balances

Each operation settles at the minimum whole-person 60% clear. Branch balances include only the scheduled purchases listed; no purchase changes settlement or outcomes.

| # | Terminal | Wave | People | Boarded | Earned (CR) | No purchase end (CR / TR) | `early_commerce` end (CR / TR) | `automation_first` end (CR / TR) | Scheduled purchase results by branch |
|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `tinbell` | `TINBELL_01` | 3 | 2 (66.7%) | 16 | 136 / 1 | 61 / 1 | 66 / 1 | `early_commerce`: Queue Rails: purchased<br>`automation_first`: Service Tempo: purchased |
| 2 | `tinbell` | `TINBELL_02` | 4 | 3 (75.0%) | 18 | 154 / 2 | 79 / 2 | 84 / 2 | `early_commerce`: none<br>`automation_first`: none |
| 3 | `tinbell` | `TINBELL_03` | 6 | 4 (66.7%) | 20 | 174 / 3 | 9 / 3 | 104 / 3 | `early_commerce`: Self-Service Ticket Kiosk: purchased<br>`automation_first`: none |
| 4 | `tinbell` | `TINBELL_04` | 6 | 4 (66.7%) | 20 | 194 / 4 | 29 / 4 | 124 / 4 | `early_commerce`: none<br>`automation_first`: none |
| 5 | `tinbell` | `TINBELL_05` | 8 | 5 (62.5%) | 22 | 216 / 5 | 51 / 5 | 146 / 5 | `early_commerce`: none<br>`automation_first`: none |
| 6 | `tinbell` | `TINBELL_06` | 8 | 5 (62.5%) | 22 | 238 / 6 | 73 / 6 | 168 / 6 | `early_commerce`: none<br>`automation_first`: none |
| 7 | `slate-steps` | `SLATE_01` | 8 | 5 (62.5%) | 22 | 260 / 7 | 95 / 7 | 190 / 7 | `early_commerce`: none<br>`automation_first`: none |
| 8 | `slate-steps` | `SLATE_02` | 10 | 6 (60.0%) | 24 | 284 / 8 | 119 / 8 | 214 / 8 | `early_commerce`: none<br>`automation_first`: none |
| 9 | `slate-steps` | `SLATE_03` | 10 | 6 (60.0%) | 24 | 308 / 9 | 143 / 9 | 238 / 9 | `early_commerce`: none<br>`automation_first`: none |
| 10 | `slate-steps` | `SLATE_04` | 12 | 8 (66.7%) | 28 | 336 / 10 | 171 / 10 | 266 / 10 | `early_commerce`: none<br>`automation_first`: none |
| 11 | `slate-steps` | `SLATE_05` | 12 | 8 (66.7%) | 28 | 364 / 11 | 199 / 11 | 294 / 11 | `early_commerce`: none<br>`automation_first`: none |
| 12 | `slate-steps` | `SLATE_06` | 14 | 9 (64.3%) | 30 | 394 / 12 | 109 / 12 | 94 / 12 | `early_commerce`: Queue Marshal: purchased, Information Kiosk: unaffordable (short 1 CR), East Wing Expansion: unaffordable (short 211 CR)<br>`automation_first`: Queue Marshal: purchased, Information Kiosk: purchased, East Wing Expansion: unaffordable (short 226 CR) |
| 13 | `gull-market` | `GULL_01` | 12 | 8 (66.7%) | 28 | 422 / 13 | 137 / 13 | 122 / 13 | `early_commerce`: none<br>`automation_first`: none |
| 14 | `gull-market` | `GULL_02` | 13 | 8 (61.5%) | 28 | 450 / 14 | 165 / 14 | 150 / 14 | `early_commerce`: none<br>`automation_first`: none |
| 15 | `gull-market` | `GULL_03` | 16 | 10 (62.5%) | 32 | 482 / 15 | 197 / 15 | 182 / 15 | `early_commerce`: none<br>`automation_first`: none |
| 16 | `gull-market` | `GULL_04` | 15 | 9 (60.0%) | 30 | 512 / 16 | 227 / 16 | 212 / 16 | `early_commerce`: none<br>`automation_first`: none |
| 17 | `gull-market` | `GULL_05` | 16 | 10 (62.5%) | 32 | 544 / 17 | 259 / 17 | 244 / 17 | `early_commerce`: none<br>`automation_first`: none |
| 18 | `gull-market` | `GULL_06` | 19 | 12 (63.2%) | 36 | 580 / 18 | 295 / 18 | 280 / 18 | `early_commerce`: none<br>`automation_first`: none |
| 19 | `driftwood-quay` | `DRIFT_01` | 16 | 10 (62.5%) | 32 | 612 / 19 | 327 / 19 | 312 / 19 | `early_commerce`: none<br>`automation_first`: none |
| 20 | `driftwood-quay` | `DRIFT_02` | 20 | 12 (60.0%) | 36 | 648 / 20 | 363 / 20 | 348 / 20 | `early_commerce`: none<br>`automation_first`: none |
| 21 | `driftwood-quay` | `DRIFT_03` | 20 | 12 (60.0%) | 36 | 684 / 21 | 399 / 21 | 384 / 21 | `early_commerce`: none<br>`automation_first`: none |
| 22 | `driftwood-quay` | `DRIFT_04` | 22 | 14 (63.6%) | 40 | 724 / 22 | 439 / 22 | 424 / 22 | `early_commerce`: none<br>`automation_first`: none |
| 23 | `driftwood-quay` | `DRIFT_05` | 24 | 15 (62.5%) | 42 | 766 / 23 | 481 / 23 | 466 / 23 | `early_commerce`: none<br>`automation_first`: none |
| 24 | `driftwood-quay` | `DRIFT_06` | 24 | 15 (62.5%) | 42 | 808 / 24 | 523 / 24 | 508 / 24 | `early_commerce`: none<br>`automation_first`: none |
| 25 | `lantern-harbor` | `LANTERN_01` | 22 | 14 (63.6%) | 40 | 848 / 25 | 563 / 25 | 548 / 25 | `early_commerce`: none<br>`automation_first`: none |
| 26 | `lantern-harbor` | `LANTERN_02` | 26 | 16 (61.5%) | 44 | 892 / 26 | 607 / 26 | 592 / 26 | `early_commerce`: none<br>`automation_first`: none |
| 27 | `lantern-harbor` | `LANTERN_03` | 26 | 16 (61.5%) | 44 | 936 / 27 | 651 / 27 | 636 / 27 | `early_commerce`: none<br>`automation_first`: none |
| 28 | `lantern-harbor` | `LANTERN_04` | 31 | 19 (61.3%) | 50 | 986 / 28 | 701 / 28 | 686 / 28 | `early_commerce`: none<br>`automation_first`: none |
| 29 | `lantern-harbor` | `LANTERN_05` | 32 | 20 (62.5%) | 52 | 1038 / 29 | 753 / 29 | 738 / 29 | `early_commerce`: none<br>`automation_first`: none |
| 30 | `lantern-harbor` | `LANTERN_06` | 34 | 21 (61.8%) | 54 | 1092 / 30 | 807 / 30 | 792 / 30 | `early_commerce`: none<br>`automation_first`: none |

## Scheduled purchase attempts

| Branch | Campaign event | Purchase | Cost (CR) | Trust / campaign gates met | Credits before | Result | Credits after / deficit |
|---|---|---|---:|---|---:|---|---:|
| `early_commerce` | `TINBELL_01` | Queue Rails | 75 | Trust 0: True | 136 | bought | 61 CR |
| `automation_first` | `TINBELL_01` | Service Tempo | 70 | Trust 0: True | 136 | bought | 66 CR |
| `early_commerce` | `TINBELL_03` | Self-Service Ticket Kiosk | 90 | Trust 3: True | 99 | bought | 9 CR |
| `early_commerce` | `SLATE_06` | Queue Marshal | 120 | Trust 8: True | 229 | bought | 109 CR |
| `early_commerce` | `SLATE_06` | Information Kiosk | 110 | Trust 8: True | 109 | unaffordable | 109 CR; short 1 CR |
| `early_commerce` | `SLATE_06` | East Wing Expansion | 320 | Trust 12: True; TINBELL_06_CLEARED: True | 109 | unaffordable | 109 CR; short 211 CR |
| `automation_first` | `SLATE_06` | Queue Marshal | 120 | Trust 8: True | 324 | bought | 204 CR |
| `automation_first` | `SLATE_06` | Information Kiosk | 110 | Trust 8: True | 204 | bought | 94 CR |
| `automation_first` | `SLATE_06` | East Wing Expansion | 320 | Trust 12: True; TINBELL_06_CLEARED: True | 94 | unaffordable | 94 CR; short 226 CR |

At `SLATE_06`, no purchase holds 394 CR / 12 TR. The 320 CR East Wing Expansion alone is affordable and leaves 74 CR. Adding a new 90 CR Ticket Kiosk would cost 410 CR total, 16 CR over this balance. The [incremental redesign contract](../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md) allows moving existing fixtures at no cost, but legal placement and service impact are not established by this ledger. The 230 CR Queue Marshal + Information Kiosk demo pair and the 320 CR expansion are competing purchases at this checkpoint: together they cost 550 CR, exceeding the no-purchase balance by 156 CR, so both cannot be funded together. `early_commerce` holds 109 CR / 12 TR: Queue Marshal is bought, Information Kiosk is short 1 CR, and East Wing is short 211 CR. `automation_first` holds 94 CR / 12 TR after its earlier 70 CR Service Tempo purchase: the full demo package is bought, then East Wing is short 226 CR.

A separate matched Tinbell Service Tempo L1 counterfactual reports that service wait fell 25 ticks, from 170 to 145; boarded people remain 12 / 12 and operating margin remains 24 / 24 CR. This counterfactual is bounded model evidence from a distinct synthetic case, not an effect assumed by this affordability ledger.

## Recurring-operation evidence boundary

The source-hash-verified first-profitable-cycle probe uses fixed starting layouts, no purchases, default Retry Assistance and base Dispatch. Its final successful Tinbell settlement is at 258 CR / 11 TR (`fresh simulate_campaign_with_retry_assistance result; final successful attempt settlement`). This checkpoint is separate from the minimum-person first-clear-only 60% cash row above. `regional-connection` Cycle 1 yields +24 CR operating margin; 20 bounded repeats yield +610 CR cumulative margin and end at 868 CR. Cycle 1 matched the authored schedule: 12 of 12 people board and earn 24 CR in fares. This is a conditional authored-settlement scenario, not a live save, unique player state, or universal guarantee. Other purchases, layouts, contracts, stock, and policies can change the result; these values are not purchase payback or a typical-player forecast.

The probe's 20-cycle continuation keeps Tinbell focused and follows deterministic seeded demand and reputation progression in memory; it is a bounded sensitivity, not the five-cycle Coastal Service Charter. Operating margin is fares plus sales minus consumed-stock wholesale value; capital costs and inventory-order cash flow are separate.

| Cycle | Demand / on time | Fares (CR) | Sales (CR) | Consumed-stock wholesale (CR) | Operating margin (CR) | Cumulative margin (CR) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 12 / 12 | 24 | 0 | 0 | 24 | 24 |
| 2 | 12 / 12 | 24 | 0 | 0 | 24 | 48 |
| 3 | 12 / 12 | 24 | 0 | 0 | 24 | 72 |
| 4 | 14 / 14 | 28 | 0 | 0 | 28 | 100 |
| 5 | 14 / 13 | 26 | 0 | 0 | 26 | 126 |
| 6 | 14 / 13 | 26 | 0 | 0 | 26 | 152 |
| 7 | 16 / 14 | 28 | 0 | 0 | 28 | 180 |
| 8 | 16 / 16 | 32 | 0 | 0 | 32 | 212 |
| 9 | 16 / 15 | 30 | 0 | 0 | 30 | 242 |
| 10 | 18 / 14 | 28 | 0 | 0 | 28 | 270 |
| 11 | 18 / 14 | 28 | 0 | 0 | 28 | 298 |
| 12 | 18 / 18 | 36 | 0 | 0 | 36 | 334 |
| 13 | 18 / 16 | 32 | 0 | 0 | 32 | 366 |
| 14 | 18 / 15 | 30 | 0 | 0 | 30 | 396 |
| 15 | 20 / 18 | 36 | 0 | 0 | 36 | 432 |
| 16 | 20 / 18 | 36 | 0 | 0 | 36 | 468 |
| 17 | 20 / 18 | 36 | 0 | 0 | 36 | 504 |
| 18 | 20 / 17 | 34 | 0 | 0 | 34 | 538 |
| 19 | 20 / 19 | 38 | 0 | 0 | 38 | 576 |
| 20 | 20 / 17 | 34 | 0 | 0 | 34 | 610 |
The separate seven-strategy network report's synthetic `minimal` early row records 24 CR contribution margin in Cycle 1. It is a distinct summary scenario and does not model this purchase path or later milestone timing. Do not treat it as player-global profitability evidence.

The Coastal Service Charter is a five-cycle endgame objective after all five terminals are commissioned. The Credits/Trust value shown for that row is the campaign balance before Charter Cycle 1, not a result of completing the five cycles; the Charter adds no flat Credits or Trust in the authored economy data.

## Inputs and provenance

The source hashes below identify the files used to produce this report. Re-run `python GameSheet/05_Economy_and_Balancing/simulations/milestone_pacing_ledger.py` from the repository root to regenerate it.

| Input | Project-relative path | SHA-256 |
|---|---|---|
| Campaign operations | `../06_Progression_and_Content/content_database.json` | `8700be19d13a31c44d0bc259b201bb83bc1e5f3fa3a71131162437334a335263` |
| Economy and purchase costs | `data/economy.json` | `0082f8a3deba7458acbafcebc3b2afc55320ddbf451549a45ef9d18de2971b22` |
| Milestone event definitions | `../06_Progression_and_Content/PROGRESSION_AND_UNLOCKS.md` | `ecf76808e3c55e14fbae6cd1333d7d84c4f61ddcc945584b7c20a1bbb5c77dc9` |
| Incremental redesign contract | `../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md` | `f33fe344828eb1d6c63fccdd2d23afe011646b5d9b3901604b16327487afb692` |
| Clear-floor settlement method | `simulations/campaign_budget_simulator.py` | `7c91d2f04a5a807d9d55d01338b9c1a00ded444eb4e40f87078944dd67af209f` |
| Synthetic network boundary | `../outputs/simulations/incremental_network_results.md` | `1acb37c1657ba6d1915902217abf33c8ce2f41ab16fe39a5f3ca63044554ada6` |
| Source-hashed earliest-cycle probe | `../outputs/simulations/first_profitable_recurring_cycle.json` | `ab3fba9066d6a3bceac7d8562263268c6ffd6e786ae58ddd01c5eca83d136fc2` |
| Bounded Service Tempo counterfactual | `../outputs/simulations/incremental_upgrade_level_counterfactual_results.json` | `0f31e738ecc5d75f56442bf89d5c8bd6e11d4e83bd5406e2796943f0ba8a5ac4` |

The operation IDs and milestone descriptions are drawn from [the campaign content](../06_Progression_and_Content/content_database.json) and [Progression and Unlocks](../06_Progression_and_Content/PROGRESSION_AND_UNLOCKS.md); exact prices, Trust gates, scopes, and effects come from [economy.json](data/economy.json). The no-purchase settlement delegates to [campaign_budget_simulator.py](simulations/campaign_budget_simulator.py). Fixture movement terms are in the [incremental redesign contract](../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md). The synthetic network boundary is in [incremental_network_results.md](../outputs/simulations/incremental_network_results.md), and the separate bounded upgrade comparison is [incremental_upgrade_level_counterfactual_results.json](../outputs/simulations/incremental_upgrade_level_counterfactual_results.json).

No player-minute estimate is made. Campaign cash and Trust here are conditional arithmetic only; layout space, fixture placement, route outcomes, queue waits, operational effects, cycle profit, runtime save behavior, player experience, and commercial viability are not established by this ledger.
