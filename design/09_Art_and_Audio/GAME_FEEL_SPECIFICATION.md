# Game Feel and Feedback Specification

**Status:** Production-facing proposal for presentation and event mapping. Not implemented, runtime-tested, or player-validated.

**Scope:** Input, state, visual, audio, UI and accessibility feedback for *Last Stop Market*.
**Design authority:** [Master Game Design](../MASTER_GAME_DESIGN.md), [Gameplay Systems](../04_Gameplay_Systems/GAMEPLAY_SYSTEMS.md), and [UI/UX Design](../08_UI_UX/UI_UX_DESIGN.md) own mechanics and interface contracts. This document owns audiovisual feedback proposals only. Where a cue would suggest a new rule, the rule does not exist until separately approved.

## 1. Purpose and experience rhythm

Last Stop Market is a deterministic, pause-first ferry-terminal management game. The player plans a bounded layout, services, stock and automation; starts an authored operation or player-started Network Cycle; observes and intervenes selectively; reads the committed report; then reinvests. Setup is untimed. A live operation advances in 0.25-second simulation ticks; Network Cycles run 180 simulated seconds with departures at 90 and 180. Pause freezes the simulation, and speed changes presentation time only. No earnings accrue between operations or while the game is closed.

Feedback must make the simulation readable before it makes it expressive. The first question is whether the command registered and what state now exists. The second is why the state changed. Satisfaction effects then add restrained emphasis to meaningful success. A route line, sound, animation or score flourish may never replace the exact UI state, event log or report.

- **First seconds of an interaction:** show focus/selection, active tool, command validity and affected object/cells immediately. Keep input response perceptible within a 100 ms target; do not wait for animation or sound completion.
- **During an operating sequence:** make arrival → route assignment → queue/service → gate/cutoff traceable with persistent party and departure state. At faster speed, compress transient decoration but retain event summaries and inspectable history.
- **Across a session:** preview consequences, commit a plan, run a bounded operation, settle actual receipts and causes, then present the next available investment or operation. Routine repetition stays low intensity; upgrades and campaign/network milestones receive brief emphasis.

All durations, frequencies and effects below are **design targets**, not measured UX or performance claims. The approved visual direction is Spectral River Harbor: a quiet afterlife harbor of dark stone, practical amber lanterns, spectral cyan wayfinding, ferry service infrastructure, and a restrained river presence. Apply those materials to a reusable feedback vocabulary (outline, route trace, state icon, short transient, event row, tonal motif). Keep playable surfaces and the board unobscured.

## 2. State model and event ownership

| State | Player expectation | Presentation responsibility |
|---|---|---|
| Network/campaign map | Read commissioned nodes, route links, balances, reputation, next milestone, and Focus/Automated/Standby modes. | Persistent map state and readable next action. One-time unlock motif on an authoritative commission event. |
| Forecast / planning | Inspect schedule, passenger needs, access, capacity, stock, cost and forecast before starting. No timer runs. | Immediate selection, preview, legal/invalid explanation and before/after forecast. Quiet ambience; no ticking clock. |
| Layout and policy edit | Place, move, rotate, remove, buy, allocate stock, configure policy and prepare orders within current rules. | Preview is provisional; only explicit commit changes plan. Costs and effect scope stay visible. |
| Live operation / Network Cycle | Watch authoritative deterministic state; pause, change speed, inspect and use only legal focus-terminal interventions. | Render authoritative event transitions; keep departure strip, readiness, queues, speed and event log legible. Remote terminals expose outcomes but reject manual orders/pivots. |
| Paused | Inspect and deliberate. A Queue Marshal pivot is available only under its existing unlocked/installed/forecast conditions. | Stop simulation-bound passenger/service/queue/dispatch audio immediately. Clearly label pending command and forecast; resume applies only under existing tick semantics. |
| Settlement/report | Review committed outcome, transactions, people, Trust, CR, stock, bottleneck and next action. | Distinguish forecast from actual; link report figures to source events. Never replay a transaction or award. |
| Progression/endgame | Review newly available capabilities and objective criteria. Charter uses five ordered immutable slots, all five active each slot, one Focus and four Automated. | Present fixed schedule/criteria, per-terminal results and pooled scoring transparently. A committed poor slot remains final; interruption/retry and fresh attempts retain the current save contract. |

**Event source:** user-command feedback fires from command acceptance/rejection; simulation feedback fires from authoritative event/state transitions; report feedback fires from committed settlement; progression feedback fires once for a stable unlock/achievement ID. Presentation systems subscribe to these events and render them. They must not infer gameplay state from animation completion, frame count, visual proximity, sound playback, or predicted outcomes. A forecast may be shown as forecast, never as completed fact. Each event ID is idempotent for presentation and settlement; restore/reopen must not replay earned rewards or duplicate receipts.

## 3. Response language

1. **Immediate usability response:** selection/focus, legality, affected area, cost, denied reason, policy or destination. Stable and persistent; always available without sound or motion.
2. **State transition response:** committed placement, route/service/queue change, sale, boarding, departure, unlock. Compact icon/label/state change plus event log. Transient animation/audio can reinforce it.
3. **Satisfaction response:** brief material motion, local light/route emphasis, tonal rise or motif. Reserved for a realized improvement, purchase, commission, achievement or completed Charter result. Do not celebrate a purchase as a proven payoff; only the later report can establish modeled outcome.

**Anticipation → confirmation → outcome** should be explicit. Anticipation belongs to previews and readiness forecasts (ghost footprint, predicted route, next departure checklist). Confirmation belongs to accepted/rejected input (commit state, exact reason, no hidden cost). Outcome belongs to authoritative simulation/report state (actual route, wait, boarding, sale, settlement). A preview must not sound like success. An invalid action must not use a positive chime. Accepted commands remain deterministic and do not depend on sound, animation, or accessibility settings.

## 4. Action-to-feedback specification

“Immediate” means show the informational response in the same interaction frame / within a 100 ms target. Decorative movement durations are upper bounds for authoring and remain skippable. Frequency is expected occurrence, not a measured count: VH very high, H high, M medium, L low, R rare.

| Action / frequency | Anticipation and input response | Confirmation and outcome response | Priority / limits |
|---|---|---|---|
| Select fixture, party, queue, timetable, policy or panel (VH) | Click, confirm or focus immediately outlines target and opens its inspector; hover alone does not select. | Persistent name/state/details and focus ring; optional quiet UI tick on explicit selection only. | P3. No pulse; keyboard/controller focus matches mouse. |
| Placement/move preview (H) | Grid-snapped ghost follows input; rotate supported preview by 90°; update footprint, service access, route, queue/capacity and step-free overlays. | Legal/invalid symbol, pattern and text identify exact conflict before commit. No plan mutation until confirm. | P2. Quiet tick only when validity changes; no rapid repeated sound during drag. Respect current cancel/undo contract. |
| Commit construction/place/move (H) | Confirm focused legal preview. | UI updates object, cost (or free move), slot and access/capacity result immediately. Optional 120–180 ms small settle and short stone/metal set-down. | P2. Reduced motion is instant/static. No invented construction time, worker, debris, resource or animation lock. |
| Rotate (H) | Orientation and affected access recompute immediately in preview. | Orientation label and updated footprint; commit receives lower-intensity placement confirmation. | P2. Snap, do not spin; announce textually. Unsupported rotation retains orientation and explains why. |
| Demolish/remove (M) | Show affected route/policy/capacity and any applicable salvage result before commit. Confirm only when meaningful consequence exists. | Update plan and exact recovery amount; optional short retract/fade and muted dismantle tick. | P2. Preserve 80% pre-shift salvage and no post-start layout edits. No dramatic collapse or implied refund outside rule. |
| Upgrade/research purchase (M) | Show eligibility, prerequisite, price, scope, current/new effect, cap, activation conditions, conditional no-change. | On transaction commit update CR and node/module; brief latch/branch-line emphasis and restrained tonal rise. Later report states realized effect if any. | P2 purchase, P1 for unlock transition. No fanfare for a merely conditional level; no claim of payback absent model evidence. |
| Resource purchase/stock allocation/transfer (M) | Preview quantity, warehouse/terminal stock, capacity, price, remaining CR, par and destination. | Ledger updates on committed transaction; optional one icon/crate slide for a batch. Distinguish purchased stock from Stock Runner transfer of already-owned stock. | P2. Slider changes silent; no per-crate physical simulation or duplicate debit. |
| Passenger arrival/service/optional request (VH) | Arrival marker and count; show need/order and assigned route; queue position, overflow, service state and patience-relevant status as specified by UI contract. | Service completion changes icon/state, next destination and event row. Optional low service-family cue. | P3 routine, P2 for threshold alert. Pool passenger presentation; no per-person effect spam. |
| Commercial transaction (H) | Demand/stock remains forecast until fulfillment. | On completed optional request, commit one stable sale event, decrement one matching crate, update exact CR/receipt and remaining stock. Brief handoff/receipt effect optional. | P3. Aggregate concurrent events; suppress decorative labels at high speed while retaining ledger/event log. |
| Automation activation/policy change (L/M) | Show prerequisites, policy name, scope, eligible/blocked actions and local vs remote control. | Commit switches/map status and one policy-change confirmation; actual automated choices appear with party, destination and policy reason in log. | P2. Do not suggest a remote intervention, purchase or stock order happened if it did not. Avoid repeating “activated” each cycle. |
| Successful route assignment (H) | Forecast displays predicted destination and effect. | Actual assignment draws a short route trace; destination icon/label and policy appear. Directional bell only for a meaningful policy assignment, not every path step. | P3 routine; P2 when dispatch action materially changes forecast. Group repeats. |
| Dispatch Reroute / Priority Call accepted or rejected (M) | Preview affected eligible party/parties, current vs proposed completion, cutoff and any other waiting party outcome. Invalid order explains reason and leaves allowance unchanged. | On accepted command only, show new route/queue position and remaining order allowance; short distinct route-sweep/queue bell. | P2. No sound or token decrement on invalid/stale order. Only these two order types; no new intervention. |
| Queue Marshal policy pivot (L) | Available only while paused with installed/unlocked module and qualifying forecast change. Show side-by-side active/selected forecast and future affected parties. | Accepted choice is visibly pending; on resume, the first eligible tick uses it under existing rules; report actual result separately. | P2. No immediate re-route of already queued/served parties; no persistent policy edit implied. |
| Bottleneck warning/resolution (M) | Threshold warning appears once when authoritative state crosses existing threshold; identify queue, overflow or departure at risk. | Resolution clears badge and summarizes observed metric before/after when the report supports attribution; soft release cue optional. | P1 for explicit departure-critical state, otherwise P2/P3. ≥3 s warning repeat cooldown; no heuristic new gameplay trigger. |
| Expansion (L) | Compare current/next legal dimensions, cost, cells, fixture/build slots, route/access validation. | On purchase, reveal new edge cells (≤1 s decorative target), update map and footprint; warm latch/map note. | P2. State that expansion adds room/slots, not throughput. No zoom requirement; reduced motion swaps wipe for outline. |
| Milestone/terminal commission/achievement (L/R) | Progress and criteria visible before completion; do not hide claim rules. | On authoritative unlock, badge/map route and named capability/next action; one short motif variation. Achievement name and icon in notification/history. | P1. Once per stable ID; aggregate simultaneous notifications rather than stacking toasts. |
| Timetabled transport arrival (M) | Timetable highlights authored event and expected group count. | Arrival marker/group enters; one quiet harbor/bell cue and event row. | P2/P3. One cue per arrival event; never imply vessel control or schedule editing. |
| Departure readiness, boarding and departure/miss (M) | Persistent readiness checklist and effective cutoff/countdown (including disclosed retry assistance, where applicable). | At authored cutoff, resolve exact eligible parties/capacity; show boarded/missed counts, departed state and cause. Brief rope release/horn for departure; muted low cue for miss. | P1. Only at-risk/missed/dispatch-critical alert may duck music, ≤3 dB for ≤0.6 s. No failure-like horn for routine departure. |
| Settlement/report and repeat-cycle reward (M) | Show forecast separate from committed outcome. | Once result and summary commit together, display exact people, CR/TR, sales, stock use/margin, remote modes, bottleneck, reputation and claims; link figures to source event. | P1. Reopen/retry never re-awards claims; ordinary Network Cycles do not grant Trust. |
| Coastal Service Charter completion (R) | Fixed five-slot contract/weather/stock/focus schedule and entry requirements shown before start. | After fifth result commits, show attempt-local pooled network and per-terminal numerators/denominators, medal thresholds, best medal, all-terminal step-free status, settlements and terminal contributions; short shared network motif/map reveal. | P1 endgame. Skippable, non-blocking, no reset/abandon implication. A committed poor slot is final; interrupted unresolved slot retries same IDs without settlement. |

Priority tiers: **P0** is input focus/legality and immediate control response (persistent, no audio dependency); **P1** is deadlines, accepted critical commands, settlement and durable milestones; **P2** is planning commits, purchases, policy and useful state transitions; **P3** is routine passenger/service ambience. At capacity, preserve P0/P1 text and state, keep the latest relevant P2 event, and drop/defer duplicate P3 decoration. Never queue stale transient feedback to play after its state has changed.

After the fifth Charter slot commits, the proposed skippable finale presents only saved terminal state, recorded events and the committed medal/report; see the [Visual Progression Specification](VISUAL_PROGRESSION_SPECIFICATION.md). Reduced Motion resolves directly to the same map/result state, and captions plus persistent visual equivalents preserve every cue.

## 5. Visual, audio and UI behavior

### Visual system

Use reusable sprites/material parameters and a compact semantic palette, with redundant shape, pattern, icon and label. Route traces, selection outlines, queue badges, progress bars, footprint ghosts, status chips and brief local highlights should share meanings across terminals. Color is supplementary. Keep contrast and text size adjustable, preserve stable positions for key indicators, and avoid moving the camera to communicate routine events. Use one localized light/material pulse instead of several stacked effects. No screen shake, full-screen flash, strobe or persistent sparkle is required.

Use warm, low-key lantern light against cool stone and Spectral Cyan river reflections. Route traces and interface marks should resemble practical harbor signaling and engraved service notation. Keep local event feedback compact; no mist, water reflection, lantern bloom, or spectral accent may obscure board content or imply an uncommitted outcome.

### Audio system

Follow [Audio Design](AUDIO_DESIGN.md): master, music, environment, world effects, interface and alert buses; use the approved Spectral River Harbor palette. Provide master and per-bus control, alert mute, captions/labels and a quiet mix. Pause stops simulation-bound passenger, queue, service and dispatch cues immediately; ambience may remain. Routine queue/service/stock cues never duck music. Queue warnings fire on threshold crossing with ≥3-second repeat interval; cap service cues at four concurrent sources, dropping lower-priority duplicates. No critical sound relies on stereo position. Every sound pairs with visible state/text.

### UI and controls

The interface remains authoritative for exact numbers and reasons: current mode, terminal, CR/TR, schedule and cutoff, party needs, queue/overflow, selected speed, Dispatch Order allowance, policy, stock, forecast and event log remain inspectable. Focus/selection and disabled reasons cannot depend on hover. Mouse, keyboard and controller expose the same actions. Tooltips supplement persistent labels. Sound and VFX confirm; they do not carry legality, cost, route, cutoff, transaction, reward or failure cause.

## 6. Accessibility, reduced stimulation and throttling

- **Reduced motion:** disable camera movement, scale bounce, pulsing, screen shake, parallax, particle bursts and long reveals. Replace with immediate state updates, stable outline/pattern and short crossfade or none. It must not change simulation timing or command availability.
- **Reduced audio:** bus controls and independent master/alert mute; captions or concise event labels remain available. No essential information in audio; pause stops simulation-bound cues regardless of setting.
- **Color/readability:** never encode needs, access, route, risk or readiness by hue alone; use icon, label, pattern/shape. Text scaling and contrast presets preserve layout access. Provide magnified focus view without simulation changes.
- **Motor/cognitive access:** pause before decisions; no quick-time or reaction-only task. Remapping and keyboard/controller paths match mouse actions. Confirm destructive or financially meaningful actions only when their consequence warrants it; explain disabled actions inline.
- **Fatigue controls:** hover is silent; drag and slider motion do not chirp continuously; only validity transitions may sound during preview. Aggregate simultaneous arrivals/sales at high load. Event history preserves omitted routine effects. No repeated idle alerts, per-person coin effects, repeated unlock fanfare, or warning loops.
- **Reduced stimulation validation:** settings take effect immediately for presentation; they never alter outcome order, service, rewards, cutoffs or deterministic result. Persist according to UI settings contract.

## 7. Reuse, pooling, mix and event caps

Build feedback from a small reusable library: 3–4 placement/commit transients by material family; service-family cue variations; one route confirmation; one warning pair; one departure pair; one upgrade motif; one campaign/network motif with sparse-to-expanded arrangement; pooled route traces, selection overlays, local particles and receipt labels. Narrow pitch/timbre variations are acceptable only if semantic identity and comfort remain clear; cosmetic variation must not use gameplay randomness.

Pool passenger and transient presentation objects. Prefer short-lived sprites/meshes and material/property changes over physics debris, spawned colliders, dynamic shadows, large particle counts or multiple full-screen post effects. Set caps so saturation drops low-priority visuals/audio instead of hiding UI. Clear temporary presentation on operation exit; domain state and event history survive as specified. These are implementation proposals, not measured frame or memory claims; profile the five-terminal maximum cycle in the target Unity project before approval.

Mix/event priority is P0 control and legality, P1 critical cutoff/settlement/milestone, P2 explicit command/purchase/state, P3 routine world/service. Only missed/at-risk departure or dispatch-critical warning may duck music by at most 3 dB for up to 0.6 seconds with smooth return. No routine cue ducks music. Throttle queue warnings at ≥3 seconds; four simultaneous service sources max; drop duplicates at cap. Do not delay simulation to fit animation, audio, notification or tutorial content.

## 8. Observable acceptance criteria

These are future implementation/QA criteria, not passed results. Verify in a representative build with authored operations, maximum-load Network Cycle and Charter fixtures; include mouse, keyboard, controller, muted audio and reduced-motion runs.

1. Every player command has an immediate visible accepted/rejected/focused response; rejected commands leave simulation/plan and balances unchanged and show a readable reason.
2. Every placement preview exposes footprint, price or free-move state, route/access impact, legality and confirm/cancel state before commit; invalid preview never commits.
3. Selection, queue, party, service, transaction, route, cutoff, departure, settlement and reward states have persistent UI/event-log equivalents when all sounds and transient VFX are disabled.
4. At 1× and 8×, identical command order yields identical simulation results; speed, reduced motion/audio, captions and effect caps do not change tick outcomes or claim IDs.
5. Each audio cue maps to one authoritative event and does not play for a forecast, rejected command, duplicate restored event or unmet condition. Invalid Dispatch Orders never consume allowance.
6. Pause stops simulation-bound audio and freezes every terminal immediately; ambience follows audio settings.
7. Under maximum authored load, no more than four service cues overlap; queue warnings respect cooldown; low-priority effects are dropped before critical labels, reports or warnings.
8. The report reconciles actual event/transaction IDs, people, departure outcomes, CR/TR, stock and claims; retry/reopen does not settle twice. Charter attempt and per-terminal figures show correct pooled numerators/denominators and preserve committed-slot rules.
9. Reduced-motion mode removes specified movement/pulse/particle effects; reduced-audio/mute still leaves every essential state, reason, deadline and reward readable. Text scaling, contrast, keyboard focus, controller focus and captions remain functional.
10. Settings do not imply vessel ownership/retiming, extra intervention types, wall-clock income, throughput from expansion alone, free stock purchases, queue/capacity changes or any other unapproved mechanic.
11. No transition blocks input or delays simulation; endgame sequence is skippable and all result data remains accessible afterward.
12. In-engine QA profiles pooled effects and five-terminal maximum cycle on target hardware; no performance claim is made until measured. Player comprehension, enjoyment and fatigue require separate representative playtesting.

## 9. Source map and evidence status

This file is a proposal for the approved Spectral River Harbor direction, not proof of enjoyment, accessibility certification, runtime parity, sound mix quality, or frame performance. Gameplay has not been tested with players, and no Unity runtime presentation or production asset has been validated or approved by this specification.

- Internal GameSheet instructions: authority, design gate, deterministic simulation/presentation boundary, evidence status.
- [Master Game Design](../MASTER_GAME_DESIGN.md): §§1, 3–5, 8, 10–13; identity, pillars, loop, simulation contract, progression/Charter, art/audio/interface direction, technical and validation status.
- [Gameplay Systems](../04_Gameplay_Systems/GAMEPLAY_SYSTEMS.md): core cycle, layout/access, passenger/service model, Dispatch Orders, automation, Queue Marshal pivot, Network Operations/Charter, accessibility invariants and acceptance criteria.
- [Player Journey](../03_Player_Experience/PLAYER_JOURNEY.md): first seconds/minutes, representative sessions, Charter journey and validation slice.
- [UI/UX Design](../08_UI_UX/UI_UX_DESIGN.md): experience model, planning layout/interaction, live shift/dispatch, controls, settings, accessibility and acceptance criteria.
- [Audio Design](AUDIO_DESIGN.md): goals, event cues, ambience/music states, mix/priority, asset inventory and acceptance criteria.
- [Partner Discussion Brief](../17_Game_Presentation/PARTNER_DECISION.md): proposed player experience, growth/unlocks/recovery, Charter, and evidence boundaries.
- [Spectral River Harbor Art Direction Bible](ART_DIRECTION_BIBLE.md): approved style, material, palette, composition, and readability rules.
- [Visual Reference Index](Visual_References/VISUAL_REFERENCE_INDEX.md): primary production reference and indexed source provenance.
- [Visual progression specification](VISUAL_PROGRESSION_SPECIFICATION.md): nine-stage visual state ladder and endgame presentation.
