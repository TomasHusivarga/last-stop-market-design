# Audio Design — Full Game Concept

**Status:** Event and mix specification for the full release; no audio assets, mixes, or runtime behavior have been validated. Setting-dependent sound identity remains provisional while the six creative directions are reviewed.

Audio asset IDs and import requirements are listed in [Asset Requirements](../10_Asset_Requirements/ASSET_REQUIREMENTS.md); the interface equivalents are in [UI/UX Design](../08_UI_UX/UI_UX_DESIGN.md).

## Audio goals

Audio makes the ferry network feel inhabited and dependable, confirms useful actions, and helps the player notice a meaningful change in queue or dispatch state. It must not be required to read a route, meet a deadline, or understand a failure. The simulation remains pause-first and deterministic; sounds are triggered by authoritative state transitions, never by presentation-frame timing.

## Sound identity

Keep the mix warm, calm, and legible, with short, clean transients for operational information and a limited melodic theme for ownership of the growing network. The old brass, paper, rope, wood, and harbor-water palette describes the previous coastal comparator; it is not locked. If the partner chooses Resonant Biome, test a restrained palette of soft water, lightly resonant ceramic, manufactured wood/metal latches, and a linked three-note signal motif. Other setting choices need a matching foley palette. This is a direction proposal only; keep essential feedback tied to the same authoritative event contract below.

Music shares one memorable motif across all five terminals. Arrangement grows from a sparse solo instrument at Tinbell Pier to a small ensemble at Lantern Harbor. Terminal identity comes from a subtle timbral variation, not five unrelated themes. During a live shift, music remains steady; the game should not turn routine queue pressure into a high-stress action soundtrack.

## Event cues

| Event | Proposed cue | Rule and visual equivalent |
|---|---|---|
| Campaign or terminal opens | Brief bell and warm chord | Play once on the unlocked-state transition; show the same unlock in the campaign map |
| Fixture placed or moved | Soft wood/metal set-down | Play only after a legal placement is committed; show the footprint confirmation |
| Upgrade installed | Distinct mechanical latch followed by a short tonal rise | Play after the transaction commits; display the before/after effect and cost |
| Automation policy changed | Quiet switch/click and a two-note confirmation | Play once when Queue Marshal, Stock Runner, kiosk, or Dispatch Board policy changes; show policy name and effect |
| Queue Marshal changes route | Soft directional bell pair | Trigger when a party is assigned to a queue by the selected deterministic policy; show party and chosen queue |
| Stock Runner transfers stock | Short crate slide and inventory tick | Trigger once when a pre-shift par transfer commits; show good, available warehouse stock, destination and amount; never imply that the fixture bought stock |
| Weather warning enters forecast | Brief low wind texture | Trigger when the authored forecast becomes active; show affected exposed cells and covered route |
| Covered route upgrade installed | Warm timber latch | Trigger after the upgrade commits; show which exposed cells lose weather delay |
| Gate assignment or exception changes | Distinct gate-number chime | Trigger when Dispatch Board auto-assignment commits or a valid player exception changes assignment; show gate and affected party |
| Passenger reaches a service | Short ticket, map, or parcel cue by service type | Low-volume, one-shot; cap overlap so a busy hall does not become a stream of clicks |
| Queue crosses a warning threshold | Soft paired pulse | Trigger on threshold crossing, then cooldown; persistent queue state remains visible |
| Departure becomes ready | Clear gate chime | One cue per departure readiness transition; show the ready checklist |
| Scheduled ferry departs | Low, brief horn and rope release | Trigger from the authored timetable; show vessel/gate state and departure time |
| Reroute Dispatch Order used | Short route-sweep tone | Trigger only after a valid order changes the eligible parties’ route; show parties, predicted change, and remaining order allowance |
| Priority Call Dispatch Order used | Distinct short queue bell | Trigger only after a valid order changes one party’s queue position; show party and remaining allowance |
| Dispatch Order unavailable | Soft neutral click | Explain the invalid condition; do not deduct an order use |
| Boarding completes | Short rising chime | Trigger once when a party boards; individual-person effects are not repeated for each tick |
| Departure missed | Muted low bell | Trigger once per missed departure; report shows the affected parties and delay cause |
| Shift closes | Gentle two-note result cue | Trigger once when the authoritative result is committed; open the after-action report |
| Network milestone reached | Short motif variation | Play once per campaign milestone; show the newly available capability and next goal |
| Achievement unlocked | Concise, non-looping three-note chime, about 0.6 seconds | Play once when a local achievement is awarded; show its name and icon in the achievement notification and result history, so no information depends on hearing the cue |
| Network Operations opens | Three-note linked motif | Play once when `TINBELL_06` commissions the first terminal and as later campaign acts commission a terminal; show the new station and its active/Automated/Standby options |
| Coastal Service Charter becomes available | Fuller arrangement of the linked network motif | Play when all five terminals are commissioned and the Charter is presented; show its fixed five-cycle Focus/profile schedule and entry requirements |
| Regional Signal Network forecast opens or changes | Wider, quiet map tone | Trigger when the installed module's optional-stock coverage forecast is opened or updated; show which forecasted cycle slots and goods it covers; do not reannounce on every cycle |

The only Dispatch Order types are **Reroute** and **Priority Call**. The player can use up to two orders per shift, or four after unlocking the Dispatch Board. Ferry departure itself follows the authored timetable and is not a player-issued dispatch action.

## Ambience and music states

- **Main menu and campaign map:** a low-intensity location bed that matches the approved setting, with the shared theme beneath it.
- **Terminal planning:** local ambience only; no ticking clock while the shift is stopped.
- **Live shift:** the selected location bed, restrained transport/structure movement, service-specific sounds, and the shared music bed. Do not retain gulls, ropes, or other coastal details unless the selected setting supports them.
- **Pause:** simulation sounds stop immediately; a low neutral ambience may remain.
- **After-action report:** reduce world ambience and let the ledger interaction sit clearly in front.
- **Network Operations:** let the shared theme expand as terminals join the persistent network; return to the local terminal mix when the player leaves the network map.
- **Coastal Service Charter:** reveal the linked theme across its five fixed cycles and return to the standard network mix on attempt results; a retry attempt begins a new five-cycle sequence.
- **Regional Signal Network:** use a brief map motif only when the player opens or changes its stock-coverage recommendation; no periodic background alert.

Use five terminal ambience profiles assembled from a small shared pool that matches the eventual setting. The five locations should share a recognizable acoustic identity while differing in one or two authored environmental details. Wind and rain layers are conditional on the authored weather state. Do not author setting-specific recordings before the partner's creative choice.

## Mixing and priority

Provide master, music, environment, world effects, interface, and alert buses for the initial release. Alerts and interface cues remain audible above ambience without forcing music to duck on every passenger action. Only a missed/at-risk departure or a dispatch-critical warning may briefly lower music, by at most 3 dB for up to 0.6 seconds with a smooth return. Routine queue, service, and stock cues never duck music. Pause stops simulation-bound passenger, service, queue and dispatch cues immediately; menu/world ambience may remain. No voice performance or Voice bus is included at launch. If optional voice is added later, add a separate bus, localize and caption it, and never put essential instructions in voice alone.

Cap repeated one-shot cues. Queue warnings fire on threshold crossings with a minimum three-second repeat interval; service cues are capped to four simultaneous sources and lower-priority duplicates are dropped. No critical sound uses stereo position as its only location cue. Avoid loudness spikes, sharp high-frequency alarms, or horns that sound like failure by default.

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
- Five short terminal ambience loops assembled from reusable recordings or authored foley after the setting choice.
- Twenty-four core interface and operation cue families: campaign/terminal open, fixture placement, upgrade, automation-policy change, Queue Marshal routing, Stock Runner transfer, weather forecast, cover installation, gate assignment/exception, service, queue warning, departure ready, scheduled ferry departure, Reroute, Priority Call, order-unavailable, boarding, missed departure, shift result, network commissioning, Charter transition, achievement unlock, and Regional Signal Network forecast. Confirmation/cancel use the interface cue pair within this set.
- Ten reusable environmental recordings: water, ropes/wood, dock creak, light wind, sheltered rain, exposed rain, gull call, low crowd, medium crowd, busy crowd.
- Service-specific secondary variations for ticket, information, snack, parcel, and locker interactions.
- Optional short endgame motif transition using the shared theme.

The count includes semantic cue families, not a promise of 22 separate source files; simple pitch or timbre variations may share a source when they remain distinguishable in a busy mix.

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
10. Audio levels, overlap, frequency comfort, ducking, codec imports, and loop seams are checked in-engine against a representative busy shift before production approval.

These are design and future test criteria, not completed audio validation.
