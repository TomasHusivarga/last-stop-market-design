# Last Stop Market — Partner Overview

**Proposal:** a premium, single-player ferry-network management game with a repeatable active economy. **Requested decision:** review the redesign as the working design baseline for model calibration and prototype planning. This is not a request to approve full production.

## The concept

Last Stop Market follows a small island ferry service as it becomes a dependable regional network. Players plan terminal layouts, stock optional services, set automation policies, then start deterministic operations and intervene when queues or departures conflict. Growth comes from operating the service: no terminal earns Credits while paused between operations or while the game is closed.

The five-terminal campaign contains **30 authored operations**. After clearing `TINBELL_06`, players can start Network Operations: choose a deterministic contract and one commissioned terminal to focus. The player runs that station directly while commissioned terminals set to **Automated** complete matching local operations in the same **180-second Network Cycle**, with departures at 90 and 180 seconds. Automated terminals follow saved policies; **Standby** terminals do not run or earn. The player can focus a different terminal on the next cycle.

Fares and concession sales settle from actual service and completed requests, once per cycle-scoped event. There is no flat cycle stipend. Repeating cycles does not award Trust, and demand and stock are capped. Settled Credits can be reinvested in stock, research, service, automation, or terminal expansion. Those choices can change the capacity available on later cycles, but their earning effect and payback remain model questions, not established results. This makes repeatable income an active operating loop, not an idle timer.

Stock Runner transfer requires the installed fixture and a positive configured par. It moves owned stock only and never orders stock.

## Growth and progression

Each commissioned terminal starts at **12×8** and can expand twice, to **14×8** and then **16×8**. Each stage adds 16 legal cells, one fixture slot, and one build slot; expansion creates room for useful service, gate, or automation choices rather than granting automatic throughput.

Route Reputation ranges from 0 to 4. A terminal gains one level after three resolved cycles with at least 80% on-time service. Each level adds two generated people to its contract demand, up to 32 people per terminal operation. Reputation does not decay. Demand can be held at its current level while players prepare capacity and policies; the model must demonstrate that every demand step remains recoverable.

Trust unlocks a four-branch research tree: **Passenger Flow, Commerce, Automation, and Network**. The design specifies 24 distinct nodes, six per branch, with **36 unique purchase levels, available through up to 144 optional scoped instances**. Nodes must change an operating choice, capacity, throughput, inventory decision, accessibility/resilience, demand, or player responsibility. At least four capped, deterministic synergies connect branches. Exact prices and effects belong to the economy data and remain subject to model calibration.

Campaign mastery is recoverable. A cleared authored operation that missed its 95% Trust reward can award that one-time mastery Trust on a later qualifying replay. The replay does not repeat Credits, sales, or stock transactions. Network Cycles do not award Trust, so an easy repeatable contract cannot grind research unlocks.

## Campaign and replay

The scope preserves **30 authored operations**, **12 authored challenges**, and **three bounded free-play templates**. The five authored acts remain the onboarding and route-opening campaign. Network Operations provides repeatable active income after Tinbell is commissioned; it is not dependent on offline accrual or a prestige reset.

The endgame is a proposed five-cycle **Coastal Service Charter** using all five commissioned terminals and their saved layouts, upgrades, stock, reputation, and automation; it has not been runtime-validated. Each attempt has five ordered, immutable result slots, and each slot resolves all five terminal operations. All five terminals must be active in every slot: one Focus terminal and four Automated terminals; Standby is unavailable, and this is an entry requirement for every medal. The focus rotates once through the network. Only an unresolved interrupted slot resumes with its same IDs and seed, without settlement. A committed result, even a poor one, is final; complete the remaining ordered slots before starting a new five-slot attempt. Mid-attempt abandon/restart is not allowed. A new attempt uses new cycle IDs and preserves prior settlements, assets, and attempt records. Network on-time rate pools unique on-time people over unique generated people across all 25 terminal-cycles; terminal rates use the same person-weighted calculation across that terminal's five results. Scores and medals stay within each attempt, and the best completed medal is stored separately. The Charter awards local records and one-time achievement progress; it is a milestone, not the only repeatable earning mode.

## Product boundaries and evidence

The proposal is premium, single-player, and playable without an online service. It has no ads, microtransactions, live-service requirement, offline earnings, or wall-clock accrual. Windows/Steam and any price remain commercial hypotheses. Research uses targeted game examples and selected reviews; it can frame design questions but cannot establish audience demand, enjoyment, sales, uniqueness, or willingness to pay. Deterministic strategy, payback, and counterfactual models have run against synthetic campaign checkpoints, but no player has tested this design and no playable runtime exists. Runtime parity and new visual states remain unvalidated.

The approved mechanics contract is [Incremental Progression and Network Contract](../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md). Detailed numbers remain in the economy data. Updated concept mockups illustrate proposed mechanics only and are not runtime evidence.

## Discussion request

Please review whether this active network loop and five-cycle Charter are the right design baseline for calibration and a focused prototype. Identify any mechanic that should change before that work, and agree on the player, economy, and technical evidence required before a production decision. See the [Partner Discussion Brief](PARTNER_DECISION.md), [HTML presentation](https://tomashusivarga.github.io/last-stop-market-design/), and [Master Game Design](../MASTER_GAME_DESIGN.md).
