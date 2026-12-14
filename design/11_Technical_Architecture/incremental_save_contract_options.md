# Incremental save-contract options — historical record

**Record date:** 2026-12-13
**Status:** Historical options review, superseded by selected D-041. Its alternatives and undecided questions below preserve the pre-decision reasoning; use [the selected Incremental Progression and Network Contract](../15_Decision_Records/INCREMENTAL_REDESIGN_CONTRACT.md) and current v3 save contract for implementation. This memo does not specify the current gameplay rules.

The options, recommendations and “Director decision” prompts below are retained as originally evaluated before the selected contract. They are historical context only. D-041 resolves the principal questions by selecting an all-terminal repeatable Network Cycle with a durable open-cycle start envelope, tick-zero restart after interruption and one atomic exact-once settlement. The section at the end records how that selection supersedes these options.

## Existing contract and fit

The current contract is a stable checkpoint between operations. Active ticks, queues, command state, and provisional ledger are runtime-only; an interruption restarts the operation from its committed pre-shift checkpoint ([SAVE_SYSTEM.md, lines 5–13, 40](SAVE_SYSTEM.md); [TECHNICAL_DESIGN_DOCUMENT.md, lines 31–35, 62–72](TECHNICAL_DESIGN_DOCUMENT.md)). The save schema is strict version 2 and rejects unspecified properties ([schemas/save_data.schema.json, lines 1–18](schemas/save_data.schema.json)).

The existing checkpoint already maps to most persistent incremental state:

- Shared Credits and cumulative Trust: `payload.wallet.credits` and `.trust` ([schema, lines 127–139](schemas/save_data.schema.json)).
- Per-terminal balances can be represented by the existing `terminals[]` records if balance means a terminal-owned integer stock/inventory; `terminal.inventory` is already present. A separate spendable terminal currency is not currently modeled and would require an explicit design/schema decision ([schema, lines 26–28, 46–57](schemas/save_data.schema.json)).
- Terminal identity/layout, fixture/module placements, upgrade levels, policy IDs, par levels, inventory, and `expansionIds` are already represented per terminal ([schema, lines 30–57](schemas/save_data.schema.json)).
- Completed/available campaign progress, per-wave claims, transaction IDs, committed mutation sequence, result history and pending report are represented in the payload ([schema, lines 59–70, 127–147](schemas/save_data.schema.json)).
- Generated free-play best records are keyed by template, generator version, intensity band and seed; they are bounded records, not an active generated operation snapshot ([schema, lines 114–125, 142–145](schemas/save_data.schema.json); [SAVE_SYSTEM.md, lines 34, 38](SAVE_SYSTEM.md)).

These records support a *cycle-based incremental campaign* without persisting an active cycle: commit planning changes and resolved cycle settlement to the existing checkpoint. The distinction between an operation/wave and a hypothetical incremental cycle requires a mapping before implementation.

## Persistence options

### Option A — Keep settled-cycle checkpoints (recommended default pending design decision)

Treat each complete incremental operating cycle as an operation result or a bounded sub-operation that resolves at a deterministic boundary. During the cycle, outputs and generated events remain provisional. On resolution, one atomic result commit writes balances, inventory, upgrade/expansion changes that are earned on resolution, stable claims, report summary, pending-report pointer and the next committed mutation sequence together. An interruption discards provisional events and reloads the pre-cycle checkpoint, as the current save contract does.

This follows existing ownership: `ShiftSimulation` or the eventual cycle resolver records facts; `EconomyLedger` calculates typed transactions and stable claims; `CampaignCoordinator` updates progression; `SaveRepository` validates and commits ([SYSTEM_ARCHITECTURE.md, lines 41–54, 61–64](SYSTEM_ARCHITECTURE.md); [TECHNICAL_DESIGN_DOCUMENT.md, lines 54–58, 113–117](TECHNICAL_DESIGN_DOCUMENT.md)). It avoids active-state schema growth and keeps recovery aligned with atomic result settlement.

**Trade-off:** the player cannot resume mid-cycle after a crash/quit. That is consistent with the currently specified behavior, but the director must confirm the new game's intended cycle length and retry cost.

### Option B — Save a deterministic active-cycle command log (only if resume is required)

Keep the stable checkpoint as the authority, and separately persist a bounded active-cycle envelope containing: a stable cycle/attempt ID, a hash or version reference to the immutable start snapshot, ordered player commands with target cycle/tick and per-cycle sequence, and the last verified replay cursor/hash. On load, validate the envelope against the exact content/economy/generator versions and checkpoint hash, reconstruct the immutable start state, then replay commands deterministically to the saved cursor. Do not separately serialize derived routes, queues or balances if they can be rebuilt from the checkpoint plus command log.

This is a new persistence mode, not supported by schema v2. The technical design already proposes exportable replay evidence with content/catalog version, initial checkpoint hash, ordered commands with target ticks, final state hash and event sequence/hash ([TECHNICAL_DESIGN_DOCUMENT.md, lines 200–204](TECHNICAL_DESIGN_DOCUMENT.md)). That replay record is diagnostic design; it does not define active-save APIs or guarantee migration compatibility.

**Trade-off:** log growth, command-version compatibility, corruption/recovery complexity and replay time. If logs are bounded or compacted, a deterministic state snapshot would be needed at documented boundaries, substantially expanding the contract. Do not assume a generic event-bus or persistence API; architecture calls for typed direct module calls ([SYSTEM_ARCHITECTURE.md, lines 39–54](SYSTEM_ARCHITECTURE.md)).

### Option C — Persist active simulation snapshots (not recommended without a strong requirement)

Serialize every authoritative active field: cycle ID, integer tick, state-machine phase, generated-operation manifest, party/worker states, queue order, active jobs and remaining duration, command sequence/history, automation selections, provisional economy journal, and a snapshot of all inputs used. On recovery, validate and continue from that exact state. Derived navigation/preview/presentation data must still be rebuilt.

This conflicts directly with the current rule “No active-shift snapshot is written” and the explicit exclusion of routes, active jobs, event cursor and running queue order ([SAVE_SYSTEM.md, lines 7, 40](SAVE_SYSTEM.md)). It would need a new schema version, atomic snapshot cadence/size policy, simulation phase compatibility protocol and extensive crash-point tests. It offers resume semantics but greatly increases save, migration and determinism obligations.

## Transaction boundaries and IDs

The current exactly-once boundary is **one stable mutation/result per slot sequence**. `committedMutationSequence` advances only when the atomic checkpoint containing all associated state and transactions replaces the prior valid checkpoint. A duplicate sequence at/below the watermark is a no-op; a gap/future sequence is rejected. Result and transaction IDs derive from sequence plus deterministic ordinal, while persistent claims prevent duplicate per-wave rewards ([SAVE_SYSTEM.md, lines 13, 53, 57–59](SAVE_SYSTEM.md); [TECHNICAL_DESIGN_DOCUMENT.md, lines 54–58, 115](TECHNICAL_DESIGN_DOCUMENT.md)).

For incremental cycles, a compatible candidate boundary is:

1. Assign an immutable `cycleId` when the director-approved cycle begins. It identifies the logical scheduled/generated cycle, not each retry.
2. Assign an `attemptId` or retry ordinal for each execution attempt; interruption reuses the logical cycle but starts a fresh runtime attempt. Decide whether a normally failed attempt settles any transactions before implementing it.
3. Give runtime commands and emitted facts a monotonically increasing sequence scoped to that attempt. Never use wall-clock time, frame number, random dictionary order, or presentation callbacks as transaction ordering.
4. On normal cycle resolution, derive deterministic, stable claim IDs from explicit scope fields (campaign/terminal/cycle, event/request identity, claim type). Validate uniqueness and all event facts before creating transaction ordinals.
5. Commit balances, inventory, upgrade/expansion state changes, claims, result record, progress, report pointer and mutation watermark in one atomic checkpoint. Only acknowledge settlement after validation and replacement succeed.

The `claim` schema today scopes claims to `waveId` and permits `fare`, `sale`, `stock-consumption`, `first-clear`, and `mastery` ([schema, lines 59–62](schemas/save_data.schema.json)). If cycle settlement uses those existing claim types, each authored `waveId` must uniquely identify the relevant cycle reward scope. If not, replace/extend the scope explicitly in a later schema version; do not overload IDs with undocumented semantics.

**Director decisions:** Is cycle ID identical to existing `shiftId`/`waveId`, a sub-operation ID, or a new authored/generated ID? Are generated cycles replayable by stable seed? Does a failed but normally resolved cycle keep any currency/output? Are upgrades bought in planning, earned at settlement, or both? Are terminal balances independent currencies or only stock inventory? These choices change claim scope and atomic commit contents.

## Per-terminal state and generated operations

Keep durable investment attached to the existing terminal record: stable `terminalId`, `layoutId`, fixture `instanceId`/definition, `upgradeLevels`, `automationPolicies`, `parLevels`, `inventory`, and `expansionIds` ([schema, lines 30–57](schemas/save_data.schema.json)). Store a balance under the terminal only if game rules define it as terminal-owned; otherwise use the shared `wallet` or existing inventory. Avoid duplicating derived upgrade effects: persist levels and stable policy/expansion IDs, then rebuild effects from the versioned content/economy definitions on load ([TECHNICAL_DESIGN_DOCUMENT.md, lines 29–37](TECHNICAL_DESIGN_DOCUMENT.md)).

For generated operations:

- Persist the inputs necessary to identify/regenerate the operation (stable template/generator version, intensity/rule-set ID, seed, and cycle ID) only if it represents continuing campaign state. Existing free-play keys already provide precedent for versioned deterministic keys ([schema, lines 114–125](schemas/save_data.schema.json)).
- Keep generated parties, routes, queue state and event facts runtime-only under Option A; regenerate from the same immutable inputs after a restart. Confirm the generator is deterministic and version-stable before relying on this.
- If a generated operation must survive future generator/content revisions, store a bounded immutable operation manifest or snapshot and define its ownership/hash/size limits. This is a new decision and is not specified today.
- Do not persist derived routes, paths, legal-cell maps, visual state or caches; these are expressly rebuilt from saved plan plus validated content ([SAVE_SYSTEM.md, line 40](SAVE_SYSTEM.md)).

**Director decisions:** Which operations are authored versus generated? Which parameters uniquely determine a generated operation? Must a saved operation remain byte-for-byte identical across a content update? Which generator/version IDs are stable and available in content catalogs?

## Deterministic replay expectations

The existing deterministic contract uses an integer 0.25-second tick, fixed command order `(targetTick, commandSequence)`, authored campaign data without RNG, and a versioned seed for bounded free-play ([TECHNICAL_DESIGN_DOCUMENT.md, lines 74–85](TECHNICAL_DESIGN_DOCUMENT.md)). For an incremental operation, the director must choose a cycle clock and event order; save/replay code should not invent those rules.

Whichever persistence option is selected, verification should require:

- Same immutable initial checkpoint/content hash, generated-operation key and ordered command sequence produce the same final state and event/transaction sequence hashes.
- Replay and normal execution resolve identical terminal balances, shared wallet, inventory, upgrades, expansions, claims and result summaries.
- Reapplying a committed mutation/cycle ID returns `AlreadyCommitted` without duplicate gains; a future sequence gap is rejected.
- Crash injection before and after checkpoint replacement yields either the full old checkpoint or full new checkpoint, never partial settlement.
- Interruption under Option A discards provisional cycle facts and does not change committed balances/claims/upgrade levels; Option B resumes only when exact replay inputs and compatibility checks succeed.
- Changes to content, economy definitions, generator version, tick/phase rules, or command semantics either have a declared replay-compatibility guarantee or fail closed with a preserved recoverable save.

These are verification criteria, not assertions that replay or runtime tests exist; the project documents all such tests as planned ([SAVE_SYSTEM.md, lines 69–85](SAVE_SYSTEM.md); [TECHNICAL_DESIGN_DOCUMENT.md, lines 131–152, 200–204](TECHNICAL_DESIGN_DOCUMENT.md)).

## Migration from current version 2

The v2 checkpoint is explicitly an **unshipped draft**, and v1 is a deferred PRNG/wave candidate that must not be automatically imported. Preserve the original file and require explicit field/ID mapping for any selected wallet, inventory or placement import ([SAVE_SYSTEM.md, lines 61–67](SAVE_SYSTEM.md)).

Recommended migration sequence if the director approves a materially different incremental save model:

1. Confirm the exact checked-in schema version and whether any user saves were ever created. The docs call v2 unshipped, but deployment evidence is not present in this memo.
2. Create a one-step migration from v2 only; validate input checksum/schema/references first, transform to a new schema in memory, then validate all new invariants before writing. Retain the source save as recovery copy. Do not mutate/overwrite the source before the migrated checkpoint validates.
3. Explicitly map old terminal IDs, upgrade IDs and expansion IDs against catalogs. Preserve unchanged `wallet`, terminal inventories, fixture instances, policies, claims, progression, and mutation watermark only when semantic scope is unchanged. Do not convert a prior operation result into an incremental-cycle payout or synthesize new currency.
4. If introducing terminal balances or cycle claim scope, define a migration mapping or initialize from a documented value only after the director decides what that value means. Never infer balances from Credits, Trust, inventory or result totals.
5. Record a migration-history entry, target schema version, content hash and migration time; keep the history bounded as current v2 specifies. If mapping/compatibility is impossible, preserve the old file and offer compatible build recovery or a new slot rather than silently resetting.

## Director decision checklist

1. What is the persisted unit: authored operation, ferry shift, terminal cycle, or generated cycle?
2. On interruption, restart from pre-cycle plan or resume in-cycle? Is that behavior consistent with expected cycle duration?
3. Are Credits/Trust shared or terminal-local? Are “terminal balances” inventory, spendable currency, or both?
4. Which gains settle on a failed cycle, and which are first-clear/once-only claims?
5. Is generated content regenerated from version+seed, or retained as an immutable operation manifest across updates?
6. Are upgrades installed through planning commands, earned at cycle settlement, or applied through both paths? Which checkpoint owns their atomicity?
7. Does content migration promise deterministic replay for old cycles, or only preserve committed campaign state?

Until these are answered, Option A aligns best with current constraints: keep active cycle state runtime-only, treat each completed increment as one atomic result boundary, and persist the existing terminal/profile fields. This is an implementation recommendation conditional on preserving the present restart-on-interruption rule, not a gameplay decision or schema change.

## Superseding decision — D-041 (selected 2026-12-13)

D-041 selects a specific contract beyond the earlier options analysis:

- The save format advances from the unshipped v2 draft to a v3 draft with a durable open Network Cycle envelope. Active ticks and provisional facts remain runtime-only; an interruption restarts the same logical cycle at tick zero with the same contract, focus, seed and terminal inputs.
- One cycle processes the focused commissioned terminal plus every other commissioned terminal marked Automated in the same 180-second/two-departure simulation window. Standby terminals do not run. Every local operation uses the same deterministic simulation implementation and access validation; sequential reference execution must match simultaneous outcomes.
- The whole network result settles once in one atomic checkpoint. Cycle-scoped fare/sale/stock claims and bounded terminal result history are protected against replay by permanent cycle and mutation watermarks.
- The 30 authored operations remain replayable. A cleared replay cannot pay repeated fares, sales, stock use or first-clear CR; a previously missed 95% mastery Trust claim can be recovered once. Network cycles award no Trust.
- Five terminal layouts, upgrade levels, policy state, route reputation/progress and the two bounded expansion stages are part of the persisted state. The earlier options' undecided questions are resolved by D-041; use the linked decision record for exact product rules.

Option A's atomic settlement remains the closest starting point, but its no-open-cycle-envelope assumption is superseded. Options B and C were not selected. This is a dated record, not evidence that the v3 schema, migration or runtime is implemented or validated.
