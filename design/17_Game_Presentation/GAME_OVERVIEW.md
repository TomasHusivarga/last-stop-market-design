# Last Stop Market — Partner Overview

**Proposal:** a premium, single-player management game about operating ferry crossings in a supernatural afterlife river harbor. **Current status:** mechanics baseline D-041–D-051 / contract revision 1.8 and the Spectral River Harbor setting are selected. The setting is an art direction, not production approval. **Requested decision:** review the bounded first playable slice described below and identify any mechanics changes needed before it is built. This is not a request to approve full production.

## The concept

Last Stop Market is set in a quiet, uncanny afterlife harbor where spirits travel between river terminals by scheduled ferry. The player runs a small crossing and gradually connects five terminals into a dependable regional service. Gothic stone quays, practical amber lanterns, spectral cyan wayfinding, and ferries establish the place; the supernatural setting changes the presentation, not the operating rules. Players arrange service fixtures and accessible paths, manage limited concession stock, set policies for automated terminals, then start deterministic operations and intervene when queues or departures conflict. Growth comes from operating the service: no terminal earns Credits while paused between operations or while the game is closed.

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

The current mechanics baseline is recorded in the [Incremental Progression and Network Contract](../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md). Detailed numbers remain in the economy data. Mechanics and setting concepts are proposals and are not runtime evidence.

## Visual setting and decision

The selected setting is **Spectral River Harbor**: a calm afterlife crossing with spirit passengers, scheduled ferries, dark stone and timber terminals, cyan spectral markers, and warm amber lanterns. The owner-approved three-preview set locks the shared atmosphere, palette, silhouette language and network-scale progression: river-wide key art for the harbor and regional mood; a close terminal view for the terminal, spirits and ferry; and a five-site network finale for the connected network's culmination. The supplied production reference PNG remains the primary target for asset-level execution. These are approved visual direction concepts, not runtime screenshots, exact gameplay layouts, production assets, or performance/player validation. The direction preserves the fixed gameplay camera/grid, authored IDs and mechanics, and welcoming no-horror tone. Partners are being asked to review the game and its bounded prototype proposal, not to choose another setting. The art direction does not change the mechanics.

The following owner-approved images are **AI-assisted visual direction concepts**. They are not gameplay footage, a Unity render, exact gameplay layouts, production assets, or performance/player validation. Mechanics remain defined by the authored [progression diagram](outputs/gameplay/08_progression_sheet.svg), [Charter diagram](outputs/gameplay/07_coastal_service_charter.svg), and [Visual Progression Specification](../09_Art_and_Audio/VISUAL_PROGRESSION_SPECIFICATION.md). The concepts are original generated images; historical research images and the supplied production reference sheet are not reproduced here.

![Owner-approved direction concept: close Spectral River Harbor terminal with spirits and ferry](outputs/concept-art-preview/spectral-river-harbor-terminal-concept-02.png)

![Owner-approved direction concept: river-wide Spectral River Harbor key art](outputs/concept-art-preview/spectral-river-harbor-key-art-01.png)

![Owner-approved direction concept: five-site Spectral River Harbor network finale](outputs/concept-art-preview/spectral-river-harbor-charter-finale-03.png)

The proposed first playable slice is a 12×8 graybox presented in the selected Spectral River Harbor direction, for one authored operation, Tinbell `TINBELL_01`: three passenger parties, ticket service, one Gate A departure at 90 simulated seconds, basic pause/start controls, and a report derived from the resolved state. If built, it could establish whether this opening operation and its feedback are readable and whether the connected prototype behaves consistently. It would not validate the five-terminal network, expansions, research economy, Charter, long-term balance, player enjoyment, production cost, market demand, or performance on an unnamed target machine. Generated concept art does not constitute approved slice assets. See the [First Audiovisual Prototype Scope](FIRST_VERTICAL_SLICE.md), [Art Direction Bible](../09_Art_and_Audio/ART_DIRECTION_BIBLE.md), and [Game Feel Specification](../09_Art_and_Audio/GAME_FEEL_SPECIFICATION.md).

## Discussion request

Please review whether the bounded first playable slice is the right next proof and identify any mechanics changes needed before it. This request does not reopen setting selection or approve full production. See the [Partner Discussion Brief](PARTNER_DECISION.md), [HTML presentation](https://tomashusivarga.github.io/last-stop-market-design/), [Visual Progression Specification](../09_Art_and_Audio/VISUAL_PROGRESSION_SPECIFICATION.md), and [Master Game Design](../MASTER_GAME_DESIGN.md).
