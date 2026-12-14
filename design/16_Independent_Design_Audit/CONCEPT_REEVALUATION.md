# Concept Reevaluation — Full Game Reconstruction

> **Current-scope notice (D-041–D-050; contract revision 1.7):** This document preserves earlier audit findings as historical evidence; it does not validate the current design. Authority: [Master Game Design](../MASTER_GAME_DESIGN.md), [Project Status](../PROJECT_STATUS.md), [Incremental Progression and Network Contract](../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md), and [Incremental Goal Crosswalk](INCREMENTAL_GOAL_CROSSWALK.md). Current duration is the 1x 2h45-4h15 campaign plus first Charter planning hypothesis; optional-play duration remains unestimated. D-050 sets authored gate capacity to 20 with maximum 28 and a pressure-first assignment rule. Tested native-routing cases show no Gate B outcome gain; the earlier 27-to-29 result used an explicit provider map that is not a player control and is excluded from product evidence. Local validation passed 139 simulation tests, 8 schema tests and 96 research tests; these verify design data/models, not runtime or player behavior. Unity runtime, player, commercial, performance and production validation remain open. See [Validation Results](VALIDATION_RESULTS.md) for current evidence.
## Decision

Rebuild *Last Stop Market* as an active incremental island-ferry network management game. Keep the ferry timetable and passenger flow as the defining interaction; add an earned economy, meaningful upgrades, deterministic dispatch orders, automation and two functional terminal expansions, progressing through a persistent five-terminal network to the five-cycle Coastal Service Charter.

This is a **design decision for the complete provisional commercial blueprint**, made under the user's corrected objective. It is not a research-proven concept winner, player-tested fun claim, market-demand finding, or production approval. The previous “ready for bounded prototype” disposition evaluated a four-wave puzzle-only scope. It remains relevant as a historical test result about that earlier draft; it does not define the current product boundary.

## Why the ferry concept can support the requested experience

The original C04 concept had only a fixed room and a visitor-wave puzzle. It could not deliver the requested long-term growth by itself. The central premise can support it when progression is tied to passenger operations rather than idle income or generic store size:

- **An operation creates immediate choices.** The player lays out services, allocates stock, and configures a terminal against passenger arrivals and departure cutoffs.
- **Results produce reinvestment.** On-time fares, completed concession sales, and first-clear rewards fund stock and terminal modules; Network Trust unlocks capabilities without being spent.
- **Upgrades change play.** Kiosks add a distinct service lane, covered walkways change weather routes, a second gate changes scheduling, and dispatch/stock automation changes how the player handles conflicts.
- **Growth changes the operating problem.** Five authored terminal layouts and new route relationships introduce transfer, stock, access, weather, and overlapping-departure decisions.
- **Automation preserves an active role.** Policies handle eligible routine work; the player keeps control of layout, investment, network reliability, and a small set of explicit dispatch orders.

No idle, offline, wall-clock, or unattended earnings are used. Progress requires active operations and remains tied to deterministic outcomes.

## Corrected gameplay design at concept level

The player's cycle is:

`Review forecast → configure terminal → run and intervene → settle operation → invest and unlock → open the next route`

The simulation runs on deterministic 0.25-second ticks. Each shift starts with two planned Dispatch Orders, or four with the Dispatch Board. The player can pause instantly. **Reroute** moves up to two waiting parties to a compatible service point or gate only when the preview predicts a lower completion time. **Priority Call** moves one eligible party to the front of its current queue without skipping required services or accessibility rules. Invalid orders do not spend a token.

At concept level the economy has Credits for stock and fixture purchases, cumulative Network Trust for capability unlocks, and three bounded concession goods: Harbor Tea, Oat Cakes, and Parcel Pickup. Optional sales cannot gate boarding. Trust is never spent; no recurring wage, rent, maintenance drain, or offline income exists in the current design.

## Full progression target

The commercial campaign is five authored terminals with six operations each, followed by a three-shift authored regional endgame. Twelve authored challenges and three bounded free-play templates provide post-campaign goals. The existing terminal and wave records are design inputs; every operation must be revised to give its new system a real effect, preview, result, and reward.

| Act | Terminal | Progression role |
|---|---|---|
| I — First Crossing | Tinbell Pier | Teach ticket flow, step-free routing, an optional concession, transfer information, deterministic rain, and the first fixture purchase. The four-wave pilot is an opening slice of these six operations. |
| II — Shared Concourse | Slate Steps | Add tight service geometry, competing service demand, late arrivals, a second service point, and the first queue policy. |
| III — Market Transfer | Gull Market | Add bounded stock choice, parcel service, staggered departures, shared queues, and automatic stock transfer to a player-set par level. |
| IV — Weather Line | Driftwood Quay | Add forecastable exposed-route costs, covered walkway placement, two cutoffs, and a resilience trade-off. |
| V — Regional Hub | Lantern Harbor | Combine multiple gates, overlapping departures, transfer handoffs, automated gate assignment, and manual exceptions. |

The Island Relay endgame spans Tinbell Pier, Gull Market, and Lantern Harbor. Bronze requires at least 75% of scheduled people on time at every stop; Silver requires at least 85% overall and 80% at each stop; Gold requires at least 95% overall with no inaccessible route or unresolved mandatory request. The final reward and exact endgame economy are owned by the progression and economy specifications.

The three bounded free-play templates are a single-departure pier, a market-transfer hall, and a multi-route hub. They have fixed map, schedule, and passenger limits and award local best scores only. The base game has no procedural campaign, prestige reset, endless stat inflation, forced daily task, online leaderboard, or live-service cadence.

## Alternatives and selection fairness

| Alternative | Strength | Reason for current decision |
|---|---|---|
| Keep the four-wave puzzle as the whole game | Low-cost, testable layout choice | It misses the explicitly required economy, meaningful upgrades, automation, network growth, and endgame; retained only as an opening pilot slice. |
| Add idle or offline production | Familiar incremental convention | It separates rewards from active operating decisions and creates an unnecessary time-away economy. Active reinvestment better fits the deterministic service loop. |
| Breakwater Watch | Potentially distinct asymmetric co-op decisions | It changes the desired solo management experience and adds role, communication, accessibility, and synchronization costs. |
| Greenhouse / idle garden | Familiar stewardship and visible transformation | Existing records do not show a more distinctive interaction or stronger evidence; no saturation or demand conclusion is warranted. |
| Fallow Ledger | Long-view environmental and neighborhood change | It is currently a bounded stewardship puzzle, not a passenger-operation, upgrade, and automation loop. |

The forty-card library remains unequally researched. This reevaluation does not claim that every alternative was scored or that Last Stop Market outranks all candidates. The selection is justified by the explicit product goal and the design fit between scheduled passenger flow, active reinvestment, automation, and network expansion.

## Evidence and competitive boundary

The cross-game synthesis and selected review sample identify useful questions about legibility, visible feedback, variation, repetition, onboarding, and perceived value. The cases are purposive and survivorship-heavy; they do not prove that any mechanic caused commercial success. The 109-review sample is filtered and nonrepresentative.

The 23-listing competition sample is targeted, not a census. *Retail Empire* advertises shelf positioning, customer behavior, staffing, and store growth; *Northgate Dispatch* advertises a deterministic timetable puzzle. These establish adjacent public promises and a differentiation burden. They do not establish audience overlap, product quality, market saturation, sales, or likely demand. The proposed combination—operational growth tied to timed passenger service—must be explained through actual gameplay rather than claimed as unique.

## Why the loop could be enjoyable

| Scale | Intended payoff | Main falsifier |
|---|---|---|
| Moment | A service, route, stock, or Dispatch Order choice changes a visible queue or boarding result | Players cannot predict which party, queue, or departure a choice will help |
| Operation | A compact, forecastable shift resolves under player control with limited interventions | Players spend most of the run waiting or cannot explain why a party missed service |
| Session | Earned resources support a module that changes capacity, service, route, or attention management | Early purchases feel cosmetic, mandatory, or interchangeable |
| Campaign | Each new terminal adds a useful decision and combines learned rules | Later operations only raise counts, repeat the same layout, or automate away all meaningful choices |
| Endgame | The three-terminal Relay tests policy choices, shared-stock allocation, stop order, and dispatch exceptions | A dominant policy solves the full sequence without adaptation or stock scarcity never affects a stop |

These are design rationales and future validation targets, not claims of measured player response.

## Assumptions to keep visible

- Players will enjoy managing timed, deterministic shifts when they can plan and make a few useful in-run interventions.
- Active fares, sales, and unlocks will make growth satisfying without passive or offline earnings.
- Queue, stock and gate policies will reduce repetition while making larger networks more interesting to plan.
- The five-terminal, thirty-operation scope can maintain distinct decisions without exceeding the team's production capacity.
- The provisional 5–7 hour first-clear target, 8–12 hour mastery target, and US$12.99–14.99 price range fit the eventual audience; none is measured.

The assumption register, simulation results, and project status must carry these uncertainties through implementation. Missing player evidence is a reason to validate the design later, not a reason to leave campaign, economy, or endgame unspecified.

## References

- [Research Synthesis](../01_Research_Synthesis/RESEARCH_SYNTHESIS.md)
- [Concept Evaluation](../02_Concept_Evaluation/CONCEPT_EVALUATION.md)
- [Master Game Design](../MASTER_GAME_DESIGN.md)
- [Concept evaluation framework](https://github.com/TomasHusivarga/last-stop-market-design/blob/main/design/PUBLIC_RESEARCH_REFERENCES.md)
- [Forty-card concept library](https://github.com/TomasHusivarga/last-stop-market-design/blob/main/design/PUBLIC_RESEARCH_REFERENCES.md)
- [Opportunity matrix](https://github.com/TomasHusivarga/last-stop-market-design/blob/main/design/PUBLIC_RESEARCH_REFERENCES.md)
- [Research reliability audit](RESEARCH_RELIABILITY_AUDIT.md)
