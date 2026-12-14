# Last Stop Market — Full Game Design Package

## Start here

1. [Master Game Design](MASTER_GAME_DESIGN.md) — selected active incremental-management product design and Spectral River Harbor creative direction.
2. [Project Status](PROJECT_STATUS.md) — current evidence and validation state.
3. [Incremental Redesign Contract](15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md) — authoritative Network Cycle, progression, economy, expansion, and Charter rules.
4. [Independent Audit Summary](16_Independent_Design_Audit/EXECUTIVE_AUDIT_SUMMARY.md) — historical findings and current gates.
5. [Partner Overview](17_Game_Presentation/GAME_OVERVIEW.md) and [Partner Discussion Brief](17_Game_Presentation/PARTNER_DECISION.md) — concise proposal and open risks.
6. [Partner Presentation](https://tomashusivarga.github.io/last-stop-market-design/) — full-game proposal with the locked Spectral River Harbor concept set. The [public partner site](https://tomashusivarga.github.io/last-stop-market-design/?v=9d3051a) is refreshed from this source after accepted design changes.
7. [Requirements Traceability](14_Quality_Assurance/REQUIREMENTS_TRACEABILITY_MATRIX.csv) — source-brief requirements mapped to specifications, implementation tasks, acceptance checks, and evidence status.
8. [Asset Manifest](10_Asset_Requirements/ASSET_MANIFEST.csv) — per-asset production and validation targets.
9. [Independent Desk Reviews](14_Quality_Assurance/PLAYER_PERSPECTIVE_REVIEWS.md) and [Store/Buyer Review](14_Quality_Assurance/STORE_AND_BUYER_DESK_REVIEW.md) — heuristic reviews, not actual player or market evidence.

## Current design and decision status

**Last Stop Market** is the selected design for this package: a single-player active incremental-management game about growing an island-ferry network. Its scope is five terminals, 30 authored operations, 12 challenges, three bounded seeded free-play templates, repeatable Network Operations, eight local achievements, and a five-cycle Coastal Service Charter. After Tinbell is commissioned, the player starts a 180-second Network Cycle, chooses one contract and focus terminal, and configures other commissioned terminals as Automated or Standby. Automated terminals run independent local operations during that same active window; only actual resolved service settles income. Route Reputation increases capped demand, while four research branches and two functional terminal expansion stages provide investment choices. Queue Marshal's qualifying paused policy pivot remains available in authored and focus-terminal operations.

The selected rules and exact data paths are recorded in [D-041](15_Decision_Records/DECISION_LOG.md) and the [incremental redesign contract](15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md). An economy v3/schema draft exists and has focused structure checks; the complete content and save integration, routed economy simulation, and redesign presentation are in progress. Older static checks and the bounded no-purchase campaign ledger apply to the prior rules, not this redesign. There is no Unity game runtime or player gameplay evidence; commercial viability is unestablished and production is not approved. The Tinbell pilot is a first-play validation slice, not the product boundary.

**Spectral River Harbor is the selected creative direction, and the owner-approved three-preview set locks its shared atmosphere, palette, silhouette language and network-scale progression.** The river-wide key art sets the harbor and regional mood; the close terminal/spirits/ferry concept sets the terminal-level read; the five-site network finale sets the connected network's culmination. The supernatural afterlife transport network uses angular Gothic maritime architecture, dark slate and weathered stone, spectral cyan/teal, and restrained amber lantern light. The supplied production reference sheet remains the primary target for asset-level execution; [Art Direction Bible](09_Art_and_Audio/ART_DIRECTION_BIBLE.md) is the governing written specification. The [visual reference index](09_Art_and_Audio/Visual_References/VISUAL_REFERENCE_INDEX.md) records source provenance and transfer limits. These are approved visual direction concepts, not runtime screenshots, exact gameplay layouts, production assets, or evidence of Unity rendering quality. They do not change the fixed gameplay camera/grid, authored IDs, mechanics or no-horror/welcoming tone. Runtime readability, accessibility, performance, player response, commercial viability, and production approval remain unverified. The local standalone presentation and [public partner site](https://tomashusivarga.github.io/last-stop-market-design/?v=9d3051a) now carry the owner-approved concept set; refresh the mirror after future source changes.

This design package supports the repository's reusable asset-production mission: game-specific requirements live here, while asset workflows and tools remain reusable. Do not add gameplay systems to compensate for an asset that misses its requirements. Keep this product's requirements inside the stated game scope; do not add staff/payroll, offline or idle earnings, a city simulator, random upgrade cards, prestige resets, mandatory grinding, player-assigned vessels, online multiplayer, a live-service cadence, or new paid services.

## Folder map

| Folder | Purpose |
|---|---|
| `01_Research_Synthesis`–`15_Decision_Records` | Design-owner documents and candidate data |
| `16_Independent_Design_Audit` | Audit evidence, historical findings and current quality gates |
| `17_Game_Presentation` | Partner-facing overview, discussion brief, provenance, and visual presentation |
| `outputs/presentation` | Generated concept art, nine gameplay scene mockups, and twelve system/UI concepts only |

## Evidence boundary

The selected game and mechanics baseline is a project decision, not a research-proven concept ranking. Spectral River Harbor is the selected visual setting; the older candidate slate and recommendation are historical and do not reopen selection. Research is purposive and targeted; it does not establish player enjoyment, demand, sales, price, retention, or market size. Queues are intentionally logical and nonblocking: parties still route through the grid, but waiting passengers do not occupy movement cells. The previous bounded campaign model clears all 30 operations on one no-purchase path on authored layouts; it is not evidence for the new economy. Network income, strategy balance, upgrade payback, expansion geometry, save migration, runtime parity, and queue visual readability remain unvalidated. Duration and investment payback figures are hypotheses. Generated images are concepts, not redesign evidence, runtime screenshots, exact gameplay layouts, or approved production assets. Start with the [Art Direction Bible](09_Art_and_Audio/ART_DIRECTION_BIBLE.md), [Game Feel Specification](09_Art_and_Audio/GAME_FEEL_SPECIFICATION.md), [Visual Progression Specification](09_Art_and_Audio/VISUAL_PROGRESSION_SPECIFICATION.md), and [first Unity reference scene plan](09_Art_and_Audio/FIRST_UNITY_REFERENCE_SCENE.md).

## Validation and release path

Use the [Production Roadmap](13_Production_Planning/PRODUCTION_ROADMAP.md) and [QA Plan](14_Quality_Assurance/QA_AND_TESTING_PLAN.md): complete canonical data and save contracts, integrate deterministic routed simulation, test the strategy matrix and five-terminal Charter, build and inspect the planned audiovisual reference scene in the actual Unity project, run the Tinbell first-play study and representative runtime validation, then pass the vertical-slice, full-content, and release gates. Preserve the separation between design, technical, gameplay, commercial, and production status. Keep generated assets under `outputs/` and preserve unrelated repository changes.
