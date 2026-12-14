# Production Feasibility Audit

> **Current-scope notice (D-041–D-050; contract revision 1.7):** This document preserves earlier audit findings as historical evidence; it does not validate the current design. Authority: [Master Game Design](../MASTER_GAME_DESIGN.md), [Project Status](../PROJECT_STATUS.md), [Incremental Progression and Network Contract](../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md), and [Incremental Goal Crosswalk](INCREMENTAL_GOAL_CROSSWALK.md). Current duration is the 1x 2h45-4h15 campaign plus first Charter planning hypothesis; optional-play duration remains unestimated. D-050 sets authored gate capacity to 20 with maximum 28 and a pressure-first assignment rule. Tested native-routing cases show no Gate B outcome gain; the earlier 27-to-29 result used an explicit provider map that is not a player control and is excluded from product evidence. Local validation passed 139 simulation tests, 8 schema tests and 96 research tests; these verify design data/models, not runtime or player behavior. Unity runtime, player, commercial, performance and production validation remain open. See [Validation Results](VALIDATION_RESULTS.md) for current evidence.
> **Status (2026-12-13): Historical planning audit of an earlier pilot-first recommendation.** The scope hierarchy below is not current product scope: the current design includes five terminals, 30 authored operations, 12 challenges, three bounded free-play templates, a persistent active network, two expansion stages, and a five-cycle Coastal Service Charter. Terminals expand from 12×8 through 14×8 to 16×8. TINBELL_01–04 are only a first-play validation slice. The person-month ranges are low-confidence desk estimates and must be recalculated against the current content, team, schedule, and budget before production approval. Current authority: [Master Game Design](../MASTER_GAME_DESIGN.md), [Project Status](../PROJECT_STATUS.md), [Production Roadmap](../13_Production_Planning/PRODUCTION_ROADMAP.md), and [Final Design Review](../14_Quality_Assurance/FINAL_DESIGN_REVIEW.md).

## Boundary and assumptions

The former 48–64 person-month estimate assumed three core contributors but had no task estimates, named team, skill evidence, budget, or rate. It is not a calendar forecast. The following estimates cover a compact premium PC product with the former five-terminal / 30-wave / 12-challenge scope, save/load, accessibility, localization and release work. They are low-confidence desk estimates, not a hiring plan. No AI-generation efficiency discount is applied; generated assets still require selection, consistency, correction, import and review.

## Bottom-up planning envelope

| Workstream | Optimistic PM | Expected PM | Pessimistic PM | Scope driver |
|---|---:|---:|---:|---|
| Preproduction, player research and direction | 3 | 5 | 7 | Candidate comparison, tests, requirements and design iteration |
| Core simulation, path/queue behavior and tooling | 9 | 13 | 20 | Determinism, routing, state transitions, reports, validators |
| UI, input and accessibility | 5 | 8 | 12 | Build view, route overlays, controller/focus, scaling and accessibility review |
| Art, animation, environments and integration | 7 | 10 | 16 | Five distinct terminals, reusable fixtures/passengers, consistency and engine import |
| Campaign/challenge design and authored content | 6 | 9 | 14 | 30 waves, 12 challenges, balancing and repeated review |
| Audio, narrative, localization and store assets | 3 | 5 | 8 | Cue design, vignettes, text expansion and marketing package |
| Save, reliability, performance and platform QA | 5 | 8 | 13 | Migration, corruption recovery, device/input/performance coverage |
| Release prep and initial support | 2 | 4 | 6 | Steam build, demo, launch material, support and patch readiness |
| **Subtotal** | **40** | **62** | **96** |  |
| Rework reserve (about 8% / 10% / 10%) | **3** | **6** | **10** | Correlated schedule, usability and integration failures |
| **Total** | **43** | **68** | **106** |  |

Person-months are total team effort, not elapsed months. The expected range assumes a team can cover gameplay engineering, UI, art, design and QA without a major skill gap; missing expertise can move effort toward the high case. The optimistic case assumes early success on the core loop and strong asset reuse. The pessimistic case includes substantial rework and content cuts but not a major engine/tool replacement.

The expected 68 PM is above the earlier 48–64 PM range. This does not imply the potential opportunity justifies that cost; there is no verified commercial opportunity or confirmed labor rate.

## Scope hierarchy

- **Essential to the identity test:** one fixed hall; authored arrivals; ticket service; visible route/queue; departure cutoff; report that explains outcome; controlled generic-shop comparison.
- **Essential only if prototype succeeds:** robust player-facing UI/input, accessible route rules, save between waves, content validation, a small authored campaign, audio feedback, target build QA.
- **Valuable but optional:** market requests, transfers, residents/vignettes, alternate terminals, weather, challenges, visual harbor upgrades.
- **Defer until validated:** 30-wave campaign, 12 challenges, free play, second gate, automation tree, 24-crate economy, full controller/Deck target, localization and premium price decision.
- **Remove from current candidate:** incremental/idle positioning, offline growth, real-time production, large store economy, multiplayer and procedural campaign.

## Lowest-cost route

Spend first on the paper/clickable four-wave experiment and a small runtime only if participants show comprehension, consequential choice and voluntary continuation. If the ferry condition does not beat the matched shop control on those observations, stop before commissioning a terminal set or building campaign infrastructure. No production go/no-go is made here.
