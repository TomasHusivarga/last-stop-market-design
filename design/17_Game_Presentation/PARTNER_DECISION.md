# Partner Discussion Brief — Last Stop Market

## Decision requested

The D-041–D-051 mechanics baseline / contract revision 1.8 and the Spectral River Harbor setting are selected. Please review whether to build the bounded first playable slice described below and identify any mechanics changes needed before it. This decision does not approve full production, a budget, or public commercial claims.

## Visual direction review

The selected setting is **Spectral River Harbor**, a quiet supernatural crossing where spirit passengers travel between dark stone terminals by scheduled ferry. The owner-approved three-preview set locks the shared atmosphere, palette, silhouette language and network-scale progression: river-wide key art for the harbor and regional mood; a close terminal view for the terminal, spirits and ferry; and a five-site network finale for the connected network's culmination. The supplied production reference PNG remains the primary target for asset-level execution. These are approved visual direction concepts, not gameplay footage, a Unity render, exact gameplay layouts, production assets, or performance/player validation. The direction preserves the fixed gameplay camera/grid, authored IDs and mechanics, and welcoming no-horror tone. Gothic maritime forms, cyan spectral wayfinding, and warm amber lanterns give the terminals a consistent visual identity. The setting affects presentation only; the established management, economy, progression, and operations rules remain those in the design contract. This partner review does not ask for a new setting selection.

The images below are **owner-approved AI-assisted visual direction concepts**. They are not gameplay footage, a Unity render, exact gameplay layouts, production assets, or performance/player validation. The authored [progression diagram](outputs/gameplay/08_progression_sheet.svg), [Charter diagram](outputs/gameplay/07_coastal_service_charter.svg), and [Visual Progression Specification](../09_Art_and_Audio/VISUAL_PROGRESSION_SPECIFICATION.md) define the mechanics. Historical research images and the supplied production reference sheet are not reproduced here.

![Owner-approved direction concept: close Spectral River Harbor terminal with spirits and ferry](outputs/concept-art-preview/spectral-river-harbor-terminal-concept-02.png)

![Owner-approved direction concept: river-wide Spectral River Harbor key art](outputs/concept-art-preview/spectral-river-harbor-key-art-01.png)

![Owner-approved direction concept: five-site Spectral River Harbor network finale](outputs/concept-art-preview/spectral-river-harbor-charter-finale-03.png)

## Proposed first playable slice

Keep the initial playable proof bounded: a 12×8 graybox presented in the selected Spectral River Harbor direction, one authored Tinbell `TINBELL_01` operation, three passenger parties, ticket service, one Gate A departure at 90 simulated seconds, pause/start controls, and a result report derived from resolved state. If completed, this slice could show whether the opening operation and its feedback are readable and whether the connected prototype behaves consistently. The generated concept art is not approved production content.

It would not establish the five-terminal network, expansion progression, research economy, Charter, long-term balance, player enjoyment, production cost, market demand, or performance on an unnamed target machine. It would not approve full-game production. See the [First Audiovisual Prototype Scope](FIRST_VERTICAL_SLICE.md) for proof boundaries and acceptance evidence.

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

Please say whether this bounded slice is the right next proof and list any specific contract changes needed before it. This is a review of the selected working baseline for calibration/prototype planning, not approval of full production. See the [approved redesign contract](../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md), [Partner Overview](GAME_OVERVIEW.md), and [Master Game Design](../MASTER_GAME_DESIGN.md).
