# Audio Design — Full Game Concept

**Status:** Event and mix specification for the full release; no audio assets, mixes, or runtime behavior have been validated. The approved sound identity is Spectral River Harbor.

Audio asset IDs and import requirements are listed in [Asset Requirements](../10_Asset_Requirements/ASSET_REQUIREMENTS.md); the interface equivalents are in [UI/UX Design](../08_UI_UX/UI_UX_DESIGN.md).

## Audio goals

Audio makes the ferry network feel inhabited and dependable, confirms useful actions, and helps the player notice a meaningful change in queue or dispatch state. It must not be required to read a route, meet a deadline, or understand a failure. The simulation remains pause-first and deterministic; sounds are triggered by authoritative state transitions, never by presentation-frame timing.

## Sound identity

Keep the mix calm, legible, and quietly otherworldly. Use soft river wash, distant ferry hull and rope, low stone-room reflections, restrained lantern-like tonal warmth, and brief spectral overtones on signal events. Operational cues remain crisp and short; spectral color is reserved for wayfinding, network links, and committed milestones. Avoid horror drones, ghost voices, ominous stingers, and continuous supernatural effects. Every cue remains tied to the authoritative event contract below.

Music shares one memorable motif across all five terminals. Arrangement grows from a sparse solo instrument at Tinbell Pier to a small ensemble at Lantern Harbor. Terminal identity comes from a subtle timbral variation, not five unrelated themes. During a live shift, music remains steady; the game should not turn routine queue pressure into a high-stress action soundtrack.

## Event cues

Durations and throttles in this table are **authoring targets**, not measured mix or accessibility results. Duration is the full one-shot length; trigger only from the named authoritative event. Keep the visual/event-log result even when a cue is capped, muted, or dropped. Deduplicate restored events by stable event ID. Never delay input or simulation for a cue.

| Event | Proposed cue and duration target | Authoritative trigger and visual equivalent | Rate, cap, and repetition target |
|---|---|---|---|
| Campaign or terminal opens | Brief bell and warm chord; 400–700 ms | Play on the unlocked-state transition; show the same unlock on the campaign map. | Once per stable unlock ID; do not replay on load or restore. If it coincides with Network Operations commissioning, combine as one linked motif. |
| Fixture placed or moved | Soft stone/metal set-down; 80–160 ms | Play only after a legal placement is committed; show the footprint confirmation. | One per committed placement/move event; previews and drag do not sound. |
| Upgrade installed | Mechanical latch and short tonal rise; 350–600 ms | Play after the transaction commits; display the before/after effect and cost. | One per committed purchase event; no cue for an ineligible, capped, or conditional level with no resolved change. |
| Automation policy changed | Quiet switch/click and two-note confirmation; 100–180 ms | Play once when Queue Marshal, Stock Runner, kiosk, or Dispatch Board policy changes; show policy name and effect. | One per committed policy-change event; do not repeat when the saved policy runs on a later cycle. |
| Queue Marshal changes route | Soft directional bell pair; 90–150 ms | Trigger only on an authoritative party-to-queue assignment by the selected deterministic policy; show party and chosen queue. | At most one route cue per terminal per rolling 1 s and four concurrent route cues across the five-terminal network. Group same-window repeats; drop excess audio cues while keeping every assignment in UI/history. |
| Stock Runner transfers stock | Short crate slide and inventory tick; 80–140 ms | Trigger once when a pre-shift par transfer commits; show good, available warehouse stock, destination and amount; never imply that the fixture bought stock. | One cue per terminal-cycle transfer batch, not per crate or good; deduplicate by transfer event ID. |
| Weather warning enters forecast | Brief low wind texture; 150–250 ms | Trigger when the authored forecast becomes active; show affected exposed cells and covered route. | Once per authored weather-profile activation for that operation; reopening the forecast is silent. |
| Covered route upgrade installed | Low stone/metal latch with spectral overtone; 120–250 ms | Trigger after the upgrade commits; show which exposed cells lose weather delay. | One per committed installation; do not repeat for each cell. |
| Authored passenger arrival group | Quiet harbor bell; 150–250 ms | Trigger once when the scheduled arrival event creates its stable party group; show the group count and event row. | One per authored arrival event ID; at most one arrival cue per terminal per rolling 1 s and four concurrent arrival cues across the five-terminal network. Group same-window repeats and drop excess audio, retaining every party and event row. |
| Gate assignment or exception changes | Distinct gate-number chime; 100–180 ms | Trigger when Dispatch Board auto-assignment commits or a valid player exception changes assignment; show gate and affected party. | Once per authoritative assignment-change event; group simultaneous changes and defer to critical alerts under the global mix priority. |
| Passenger reaches a service | Short ticket, map, or parcel cue by service type; 80–160 ms | Low-volume, one-shot on a completed service event; show the service result. | Four simultaneous service sources maximum across the scene; drop lower-priority duplicates at cap and retain event rows. Never play per simulation tick. |
| Queue crosses a warning threshold | Soft paired pulse; 120–220 ms | Trigger on an authoritative threshold crossing; persistent queue state remains visible. | Once per affected queue/departure crossing, with at least 3 s before repeating for that same condition; no looping warning. |
| Departure becomes ready | Clear gate chime; 100–180 ms | One cue per departure-readiness transition; show the ready checklist. | Once per authored departure event; no repeat while readiness remains true. |
| Scheduled ferry departs | Low, brief horn and rope release; 220–400 ms | Trigger from the authored timetable; show vessel/gate state and departure time. | Once per recorded departure event; no failure-like horn for a routine departure. |
| Reroute Dispatch Order used | Short route-sweep tone; 100–200 ms | Trigger only after a valid order changes the eligible parties’ route; show parties, predicted change, and remaining order allowance. | Once per accepted order event; rejected/stale orders never use this cue or consume allowance. |
| Priority Call Dispatch Order used | Distinct short queue bell; 100–180 ms | Trigger only after a valid order changes one party’s queue position; show party and remaining allowance. | Once per accepted order event; rejected/stale orders never use this cue or consume allowance. |
| Dispatch Order unavailable | Soft neutral click; 60–100 ms | Explain the invalid condition; do not deduct an order use. | At most one per focused control per 500 ms; suppress repeat clicks while its disabled reason is unchanged. |
| Boarding completes | Short rising chime; 100–200 ms | Trigger once when a party boards; individual-person effects are not repeated for each tick. | Aggregate same-departure boarding; at most one boarding cue per departure event, with exact counts in UI/report. |
| Departure missed | Muted low bell; 150–250 ms | Trigger once per missed departure; report shows the affected parties and delay cause. | One per authored departure result, not per missed person; only a newly committed result can trigger it. |
| Shift closes | Gentle two-note result cue; 300–500 ms | Trigger once when the authoritative result is committed; open the after-action report. | Once per result event ID; reopening or restoring a report is silent. |
| Network milestone reached | Short motif variation; 500–900 ms | Play once per campaign milestone; show the newly available capability and next goal. | Once per stable milestone ID; combine simultaneous notices rather than stacking motifs. |
| Achievement unlocked | Concise, non-looping three-note chime; 400–600 ms | Play once when a local achievement is awarded; show its name and icon in notification/history, so no information depends on hearing it. | Once per achievement ID; simultaneous awards share one short motif and a readable list. |
| Network Operations opens | Three-note linked motif; 500–900 ms | Play once when `TINBELL_06` commissions the first terminal and as later campaign acts commission a terminal; show the new station and its Active/Automated/Standby options. | Once per commission event; if a campaign/terminal-open cue is simultaneous, combine them rather than overlap. |
| Coastal Service Charter becomes available | Fuller linked-network motif; 800–1,200 ms | Play when all five terminals are commissioned and the Charter is presented; show its fixed five-cycle Focus/profile schedule and entry requirements. | Once when availability first transitions to true; do not repeat when opening the Charter again. |
| Regional Signal Network forecast opens or changes | Wider, quiet map tone; 100–200 ms | Trigger when the installed module's optional-stock coverage forecast is opened or updated; show which forecasted cycle slots and goods it covers. | Once per explicit open or changed forecast; do not reannounce on every cycle or unchanged refresh. |
| Charter finale begins | Shared network motif transition; 800–1,500 ms transition target | Trigger only after the fifth Charter slot result commits; use the optional endgame arrangement of the existing theme. The finale presents saved results and adds no simulation event, payout, achievement, or unlock. | Once per committed attempt; skip goes directly to the same report/map, and reopening it does not replay the transition. |

The only Dispatch Order types are **Reroute** and **Priority Call**. The player can use up to two orders per shift, or four after unlocking the Dispatch Board. Ferry departure itself follows the authored timetable and is not a player-issued dispatch action.

## Ambience and music states

- **Main menu and campaign map:** a low-intensity location bed that matches the approved setting, with the shared theme beneath it.
- **Terminal planning:** local stone-hall and river ambience only; no ticking clock while the shift is stopped.
- **Live shift:** the selected location bed, restrained transport/structure movement, service-specific sounds, and the shared music bed. Use the approved river, ferry, stone infrastructure, and lantern palette; avoid unrelated coastal bird calls.
- **Pause:** simulation sounds stop immediately; a low neutral ambience may remain.
- **After-action report:** reduce world ambience and let the ledger interaction sit clearly in front.
- **Network Operations:** let the shared theme expand as terminals join the persistent network; return to the local terminal mix when the player leaves the network map.
- **Coastal Service Charter:** reveal the linked theme across its five fixed cycles and return to the standard network mix on attempt results; a retry attempt begins a new five-cycle sequence.
- **Regional Signal Network:** use a brief map motif only when the player opens or changes its stock-coverage recommendation; no periodic background alert.

Use five terminal ambience profiles assembled from a small shared pool of river, stone-hall, ferry and lantern textures. The five locations should share a recognizable acoustic identity while differing in one or two authored environmental details. Wind and rain layers are conditional on the authored weather state. Author recordings and synthesis for the approved Spectral River Harbor direction.

## Mixing and priority

Provide master, music, environment, world effects, interface, and alert buses for the initial release. Alerts and interface cues remain audible above ambience without forcing music to duck on every passenger action. Only a missed/at-risk departure or a dispatch-critical warning may briefly lower music, by at most 3 dB for up to 0.6 seconds with a smooth return. Routine queue, service, and stock cues never duck music. Pause stops simulation-bound passenger, service, queue and dispatch cues immediately; menu/world ambience may remain. No voice performance or Voice bus is included at launch. If optional voice is added later, add a separate bus, localize and caption it, and never put essential instructions in voice alone.

Apply the event-specific caps above before allocating sources. When cues compete, keep the existing P0/P1 priority, then P2, then P3; drop or aggregate low-priority audio first. Queue warnings fire on threshold crossings with a minimum three-second repeat interval; service and route-assignment caps apply across the active scene/network, not per audio bus. Dropped audio never drops the visible state or event record. No critical sound uses stereo position as its only location cue. Avoid loudness spikes, sharp high-frequency alarms, or horns that sound like failure by default.

## Provisional delivery and mix targets

- Author uncompressed PCM WAV masters at 48 kHz / 24-bit. Deliver short interface and world one-shots as mono; ambience and music as stereo unless a specific spatial source needs a mono stem.
- Deliver loopable music and ambience as Ogg Vorbis at 192 kb/s or higher for runtime, with the PCM master retained as the source. Keep critical interface and alert one-shots as PCM WAV at runtime until Unity import testing confirms a suitable compressed setting.
- Loops must have no audible seam at normal playback and remain phase-consistent when layered. Store loop start/end markers and intended crossfade in the asset record.
- Mix music around −18 to −16 LUFS integrated per stem, ambience around −24 LUFS integrated, and one-shot cues around −18 LUFS short-term as provisional relative targets. Keep the final mixed bus below −1 dBTP; avoid a single alert peaking more than 6 dB above a normal interface cue.
- Provide a normalized reference mix and a separate quiet-mix pass. These are starting targets; confirm perceived balance, codecs, bus behavior, and headroom for optional voice if later approved in the target Unity project before approval.

No spoken narration is required. All spoken or nonverbal alerts must have an equivalent text label and optional caption. Provide a master mute and separate bus controls, including an alert-only mute preference.

## Proposed asset inventory

- One title/end-credit theme with a loopable campaign variant.
- One shared live-shift music motif with three intensity stems.
- Five short terminal ambience loops assembled from reusable recordings or authored foley for the approved setting.
- Twenty-four core interface and operation cue families: campaign/terminal open, fixture placement, upgrade, automation-policy change, Queue Marshal routing, Stock Runner transfer, weather forecast, cover installation, authored passenger arrival and service, gate assignment/exception, queue warning, departure ready, scheduled ferry departure, Reroute, Priority Call, order-unavailable, boarding, missed departure, shift result, network commissioning, Charter transition, achievement unlock, and Regional Signal Network forecast. Confirmation/cancel use the interface cue pair within this set.
- Ten reusable environmental recordings: quiet river wash, ferry hull/rope settle, stone quay resonance, light wind, sheltered rain, exposed rain, lantern mechanism, low crowd, medium crowd, busy crowd.
- Service-specific secondary variations for ticket, information, snack, parcel, and locker interactions.
- Optional short endgame motif transition using the shared theme; reuse the existing network motif and trigger it once from the committed fifth Charter result.

The 24 core event families are semantic cue families, not a promise of 24 separate source files; simple pitch or timbre variations may share a source when they remain distinguishable in a busy mix. The endgame transition reuses the shared network motif and is not an additional core cue family.

## Acceptance criteria

1. A player can complete a shift with the sound muted and still read every objective, queue state, warning, service result, and dispatch status.
2. Every cue in the event table maps to one authoritative gameplay state transition and has a visible equivalent.
3. Repeated service and queue events remain intelligible at the maximum authored shift load; duplicate cues are throttled or dropped.
4. Pause silences simulated passenger/service/dispatch activity immediately without changing the saved simulation state.
5. Master and per-bus controls persist across launches; captions and alert mute operate independently.
6. Terminal ambience changes match the active terminal; no weather cue plays when the weather state is absent.
7. Ferry cues follow authored timetable events and never imply that the player owns or assigns vessels.
8. Reroute and Priority Call cues fire only on valid orders; invalid orders are silent or use the neutral unavailable cue and never consume allowance.
9. Queue Marshal, Stock Runner, gate assignment, weather/cover, Network Operations, Coastal Service Charter and Regional Signal cues fire only on their listed state transitions and each has a persistent visual equivalent.
10. Route-assignment cues stay at no more than one per terminal per rolling second and four concurrent across a five-terminal cycle; service cues stay at four concurrent; dropped audio leaves all visible records intact.
11. Audio levels, overlap, frequency comfort, ducking, codec imports, and loop seams are checked in-engine against a representative busy shift before production approval.

These are design and future test criteria, not completed audio validation.
