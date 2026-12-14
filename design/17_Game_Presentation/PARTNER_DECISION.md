# Partner Discussion Brief — Last Stop Market

## Decision requested

Should the approved incremental redesign contract serve as the working baseline for economy calibration and prototype planning? This decision does not approve full production, a budget, or public commercial claims. Please identify any material design change before prototype work and agree what evidence would justify the next gate.

## Proposed player experience

Last Stop Market is a premium, single-player ferry-network management game. The five-terminal campaign contains 30 authored operations. Players arrange passenger services, manage bounded stock, set policies, and make dispatch decisions during deterministic operations. After clearing `TINBELL_06`, Network Operations adds repeatable income through player-started **180-second Network Cycles**.

For each cycle, the player selects a deterministic contract and one commissioned terminal to focus. That terminal accepts normal player interventions. Every commissioned terminal marked **Automated** runs one matching local operation during the same cycle, using its saved legal layout, stock, upgrades, and policies. Other commissioned terminals can remain in **Standby**, which earns nothing. The player can change the focus terminal on a later cycle. All operations use two departures, at 90 and 180 seconds.

Income follows modeled service: fares pay for on-time passengers and sales pay only for completed concession requests. There is no flat repeat-cycle stipend. Cycle-scoped claims prevent duplicate settlement, repeatable cycles grant no Trust, and passenger demand and stock have explicit caps. Paused time and closed-game time earn nothing.

## Growth, unlocks, and recovery

Each terminal expands from **12×8** to **14×8** and then **16×8**, adding 16 legal cells and a functional fixture/build pair at each stage. Expansion alone does not increase throughput.

Route Reputation is local to each terminal. Three resolved cycles at 80% or better on-time raise it by one level, up to level 4; each level adds two people to deterministic contract demand, capped at 32 people per terminal operation. Reputation does not decay. Capacity, gates, expansion, and automation prepare players for demand growth; model tests must show that no step traps progression.

The research tree has four branches—Passenger Flow, Commerce, Automation, and Network—with 24 distinct nodes and **36 unique purchase levels, available through up to 144 optional scoped instances**. Nodes and at least four capped, additive synergies must change real operating choices or service outcomes. The economy data owns exact costs, effects, prerequisites, scope, and stacking; payback remains a model result, not a promise.

Trust remains cumulative and non-spendable. A player can recover one missed 95% mastery Trust reward by replaying its cleared authored operation and meeting the threshold. That replay pays no repeat Credits, sales, or stock claims. A legal no-purchase path through the 60% authored campaign remains part of the contract.

## Content and endgame

The scope retains **30 authored operations, 12 authored challenges, and three bounded free-play templates**. The proposed five-cycle **Coastal Service Charter** uses all five commissioned terminals and their actual campaign state; it has not been runtime-validated. Each attempt has five ordered, immutable result slots; each slot resolves all five terminal operations. All terminals are active in every slot: one Focus and four Automated, with no Standby. Automation is an entry requirement for every slot and every medal, not an extra Gold check. Focus rotates through the five terminals. Only an unresolved interrupted slot resumes with its same IDs and seed, without settlement. A committed result, even a poor one, is final. Complete the remaining ordered slots before a new five-slot attempt can start; mid-attempt abandon/restart is unavailable. A new attempt uses new cycle IDs while preserving prior settlements, assets, and attempt records. Score the network by unique on-time people divided by unique generated people across its 25 terminal-cycles, and each terminal across its five results. Keep each score and medal within its attempt and store the best completed medal separately; never combine attempts. The Charter records medals and one-time achievement progress, while repeatable Network Operations remains available for active earnings.

## Product and evidence boundaries

The business model is premium, single-player, with no ads, microtransactions, or live-service requirement. The game has no offline or paused-time earnings. “Offline-capable” refers only to not requiring an online service; it does not mean background progression.

This remains a proposed design. Deterministic strategy, payback, and counterfactual models have run against synthetic campaign checkpoints; their results do not establish runtime balance or player value. The network cycle, recovery, expansions, tree, and Charter have no playable runtime validation. There is no human playtest or commercial validation. Targeted competitor research and selected reviews are nonrepresentative and cannot prove enjoyment, demand, price, sales, or market differentiation.

## Discussion questions

1. Does the focus-plus-automation cycle create enough meaningful player responsibility across five terminals?
2. Are reputation-driven demand, two functional expansion stages, and four upgrade branches a coherent progression, with adequate recovery when a player invests poorly?
3. Does the five-cycle Charter provide a clear network-level milestone while leaving active Network Operations useful afterward?
4. Which model, prototype, player-comprehension, production, and commercial results should be required before a production decision?

Please endorse this as the working baseline for calibration/prototype planning, or list the specific contract changes needed first. See the [approved redesign contract](../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md), [Partner Overview](GAME_OVERVIEW.md), and [Master Game Design](../MASTER_GAME_DESIGN.md).
