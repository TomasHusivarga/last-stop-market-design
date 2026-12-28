# Last Stop Market · The Dreaming River

[Back to the illustrated guide](https://tomashusivarga.github.io/last-stop-market-design/#plan)

**Current design · D-055 through D-060.** Build a continuously running harbor business in one explorable 3D world. This replaces the campaign clock, shift settlement, medal requirements, six-clear unlocks, timed network contracts and Charter ending in the earlier design. The old operations, code and balance reports remain useful fixtures for tests. They do not specify the live economy. This page describes intended behavior, not a shipped feature.

## First two harbors

**Partner handoff · 27 December 2026.** Start in `Assets/Em/Scenes/World.unity`. The loader adds the wide river. In the shared game only Tinbell runs a harbor business. Keep its furnished layout and credit economy as a test case. The other four shores and passing boats illustrate the map.

### First change to make

Give a new Tinbell game a planning state. Keep the land, entrance, protected lanes, gate, berth and ferry. Grant the included stands once and let the player choose their positions. The first useful result is a saved, half-built dock that can reopen for editing.

| Action | Expected result |
|---|---|
| Place Ticket, cancel an Information preview and reload twice | One placed Ticket, one unplaced Information, no extra charge and no arrivals. |
| Rotate a two-cell stand across a protected row or block the only route | Explain the blocked cell or route. Leave the prior position, inventory and balance intact. |
| Finish the essential services and open twice | One arrival clock starts. Two commuters can get tickets, board and complete a crossing. |
| Change the appearance of an occupied bench | Keep the same four places and reservations. A family of two uses two. A purely decorative item never grants seats. |

Keep the existing layout for returning players. [Placement and furniture](#building-a-dock) · [Construction saves](11_Technical_Architecture/SAVE_SYSTEM.md#restoring-construction) · [Floor and access examples](05_Economy_and_Balancing/RIVER_BALANCE.md#building-before-trade).

### Then follow the passengers

1. **At boarding**, reserve the party together. Give each person a stable member index and appearance key. Preserve the boarding order on that particular boat. Two siblings can share a colour and still need distinct entries.
2. **At departure**, freeze the list with the home shore, vessel, voyage and capacity for that sailing. Keep the number of people ready but left ashore for the upgrade comparison. A later refit takes effect when the same vessel next loads.
3. **At delivery**, capture the list before clearing the boat. In the shared Tinbell implementation, `HarborSimulation.Deliver` clears the list before logging `FerryDelivered`. That event alone cannot tell the lantern who arrived. Store the payment, delivered total and [trip receipt](#passenger-colours-from-cabin-to-lantern) together. Drive new light and sound cues from a newly committed transfer. A restored receipt shows settled history silently.
4. **On return**, an empty boat earns nothing. Keep a shore’s first successful delivery and lifetime delivered count even after the player spends its offerings. These facts let the world show progress without guessing from a wallet balance.

The simulation owns routes, seat claims, service completion, prices and receipts. Presentation owns the clerk’s stamp, passenger gestures, drifting mist and cabin light. A quiet setting, hidden model, pooled character or missed animation frame cannot delay service, cancel a seat or create a payment. Ambient wildlife and island residents use their own models and never enter a ferry manifest.

### Two docks on one clock

Use the [trial amounts](05_Economy_and_Balancing/RIVER_BALANCE.md#tinbell-implementation-table) in a separate test. At Tinbell, a 120 CR opening less a 60 CR hire and 4 CR tea order plus a 9 CR sale leaves 65 CR. Two delivered people bring the shared build to 69 CR. The trial instead leaves **65 CR and four obols**. Never award both fares.

| Test | Pass condition |
|---|---|
| Buy Slate Steps for 420 obols while Tinbell is sailing. Repeat the command and restore the pending purchase. | One debit, one site and one kit. Slate starts receiving people only after opening. Its first paid transfer makes it a working shore for shared purchases. Tinbell keeps running. |
| Deliver eight from Tinbell and three from Slate on the same tick. Restore before, between committed receipts where supported, and after. | Two distinct receipts, eleven people, +16 obols and +3 jade beads in total. Restoring a paid receipt never replays lights. Reversing the order the view reads the receipts cannot swap passengers. |
| Quote a shared signal with 20 obols and nine jade beads available. Then try with ten beads. | Show the missing bead and leave both balances alone. With both shores working, charge 20 and ten once. A boat already under way keeps its original arrival time. |
| With seven aboard, queue a pair then a single at the gate. Compare eight seats with ten. | At eight, leave with seven and keep the pair first. At ten, all three join. Check the family stays together on the bench, through the gate and aboard. |
| Pause mid-boarding, look away and repeat at 1×, 2× and 4×. | At the same simulation tick, queues, money, seat claims and ferry phases match. No progress during pause. |

### City progress

The [river city](https://tomashusivarga.github.io/last-stop-market-design/#endgame) gives the five shores a shared goal. A player should be able to return, recognize a completed repair and use it to make a harbor decision. For example, could they tell whether a family missed a sailing because the ticket line was slow or the ferry lacked seats? Keep the service queue separate from passengers ready at the gate when measuring demand.

**Build with the first two docks.** In the same save as each successful, paid passenger transfer, retain the first paid voyage for that shore and add the number of people aboard to its lifetime total. Use the existing shore, vessel and voyage identity. Keep both facts when pruning recent receipts. Ordinary spending changes only the relevant balances and purchases. The camera, animations and current wallet cannot establish what the player has earned.

| Try it | Expected result |
|---|---|
| At Tinbell, deliver a pair in the offering trial. Return empty, reload and present the same receipt again. | Two people delivered, one first voyage and four obols earned once. No extra light, sound or payment. |
| Let Tinbell earn enough to buy Slate. Buy it, place the stands and open it. | Tinbell keeps its history. Slate owns a site and can run, but has no paid voyage until its own first delivery. |
| With both ports open, settle eight from Tinbell and three from Slate off camera on the same tick. Restore on either side of payment. | Lifetime counts increase by eight and three on the correct shores, once each. Keep the two payments distinct. View order and reduced motion change neither result. |

**Leave the repairs themselves for a later decision.** A first delivery, a site purchase and a completed repair mean different things. When repairs are defined, save which ones were completed so the correct city details and Reaper appearance can return silently after a reload. Opening the fifth shore keeps ordinary sailings running. District services, prices, artwork and the ending are still in design.

## The crossing · D-056

At normal zoom, follow a single queue and see the ferry pull away. Follow it far enough that the harbor drops out of view. Ships from different islands share the last stretch to the lantern. The Reaper helps the passengers move on to another life. No battle or sorting step interrupts service.

Use the approved game-world-wide scene for the art and distances. Tinbell sits southwest, Slate northwest, Gull north, Driftwood northeast and Lantern southeast. Seven smaller settlements send their own boats into the channels. Keep these decorative trips outside player berths, money, manifests and traffic constraints.

The wide scene on its own shows twelve boats on repeating routes. In World, Tinbell’s live ferry takes over its route. For ferry service, measure each actual journey from the berth along its bends to the lantern. Test how many people are still waiting when the boat gets back before settling fares and capacity. Keep the smaller game-world scene for comparison. [See the Unity layout](https://tomashusivarga.github.io/last-stop-market-design/#progress).

## Ferry upgrades on every shore

Every player ferry can gain seats independently. Apply its upgrade on the next loading visit. Preserve the current manifest, reservations and timing. Save the upgrade against that vessel. More seats can fit inside the same hull. The eight to ten seat Tinbell trial in [River Balance](05_Economy_and_Balancing/RIVER_BALANCE.md) sets no price, increment or maximum for other boats.

Before approving scenery at any shore, check the largest supported configuration at the berth and boarding point with every dock width. Sweep the entire hull through turns on both outbound and return paths. Check passing traffic, collisions, camera visibility and journey times. Keep the existing water clear wherever dimensions or paths are still undecided.

**Slate Steps** keeps its berth and playable floor. The partner still needs to confirm vessel dimensions and pivot, gangway alignment, outbound and return waypoints, passing clearance, collision limits and timing in live service. The scenic loop cannot verify these.

## What stays fixed

- Souls arrive from five different shores. Each local body tells you where someone entered. All loaded boats sail to the Grim Reaper’s lantern at the center. Souls become lights and move on to another life. Empty boats come back. Nobody chooses a soul’s fate.
- Tinbell starts as an owned site. Buy additional sites on the four visible shores. Build and open each dock. Open docks keep serving off camera.
- Keep each local board, routes, obstacles, expansion envelope and visual bindings. A boat berth, a ticket gate and a vessel are separate resources. Pan and zoom on the same elevated axis. Keep the center reachable from every berth. Neither an exact coastline nor a final rendering or streaming solution has been selected.

| Harbor | Arrival landscape | What should stand out |
|---|---|---|
| Tinbell Pier | Bell Coast | Bell tower, short queue, first crossing |
| Slate Steps | Jade Hollow | Stepped temple, group arrivals, clear walk around the pool |
| Gull Market | Reed Delta | Sandstone and linen, optional trade alongside ticketing |
| Driftwood Quay | Snow Fjord | Snowy peaks, timber shelter, long return trip |
| Lantern Harbor | Maple Isles | Paired pavilions, arched bridge, two gate approaches |

## Working rules for the first playable build

These are changeable defaults for testing. Keep values in configuration. Reuse existing identifiers and deterministic simulation where possible. Do not copy the prices, number of boats or map distances from concept images.

### Time and commands

Use the existing simulation tick as the unit of time. Run at 1×, 2× or 4× by processing more ticks, never by multiplying a payout. Pause freezes movement, demand, patience, stock, cooldowns and money. Menus and camera changes leave time alone. While paused, previews are free and confirmed orders remain pending until unpause. No offline catch-up.

At each tick apply commands in submission order, progress existing voyages and release berths, admit arrivals, finish service and boarding, assign free capacity, then publish the ledger and view state. Break simultaneous ties by stable ID. A command has a unique ID, target and expected price. Recheck funds, ownership and placement before committing. A failed command changes nothing. Replaying a processed ID must not repeat a debit or grant.

**Partner check for the current HUD.** World still binds four speed buttons. HarborHud indexes the catalog with each button and maps keys 1, 2, 3 and 4 to 1×, 2×, 4× and 8× respectively. Move the catalog, serialized buttons, keyboard labels and shortcut loop together to three speeds. Verify keys 1, 2 and 3 select 1×, 2× and 4×, and 4 cannot select a hidden speed. Shortening only the catalog risks an invalid index.

Controller regression in the 26 December Player before focus repair. A cold D-pad path reached Open the harbor and manually served guest 1 at tick 42. Selection disappeared after Serve and again after hiring. From Staff, Up selected Serve. The ticket hire was reachable via Fleet then Up. With the clock paused at 72, the accepted row still offered a hire. Cancel returned to Staff and resume settled one hire before guest 2 started at 72. Menu selected Stock instead of pausing. Verify first direction, visible focus, single purchase, pending status, cancel, resumed automation and Menu separately. Expose pending state from the session before changing the row text. A disabled button alone cannot identify a queued hire.

Escape during a drag also closed Layout while retaining selection. Check that one press cancels just the drag and that arrow input moves either the fixture or the toolbar focus, never both.

**Shop reservations.** Until Ready edits preserve accepted orders, let the player inspect prices and open the harbor before buying. Reproduce with tea, close snack, undo, open. Reject any silent loss of an accepted order. The interim gate leaves 120 CR and 4 tea. Once preserved, the accepted order should leave 116 CR and 5 tea. Paused purchases stay available. Quote the controlled port even when the camera moves.

Expose authoritative available CR after all pending hires and orders. Never infer reservations from a disabled control. From 120, pause and queue the 60 ticket hire. One 4 CR tea takes available funds from 60 to 56. Adding the 30 information hire leaves 26. Check both command orders, cancellation, reload and a single debit after resume. Until available CR is exposed show the price, settled stock and pending quantity without a balance prediction.

**Departure stress fixture.** With both essential hires at tick 0, the normal trial defers family 107 intact at 8508 and boards it ahead of 108 at 8868. With doubled arrivals, tick 1259 docks, boards eight and departs together. Verify the last person on the actual stairs, total, cabin pulses, horn and first hull motion through the 5.6 second visual hold at 1×. Repeat at 2× and 4×. Legacy 8× is stress only. At 24 fps a ten-person sequence needing 5.83 seconds exceeds the 5.625 second outbound leg. Keep simulation timing intact.

**Pending hire handoff.** The current art checkout hides the desk offer after confirmation. It has no public pending flag. Once the partner’s 5ab3b5e is integrated, use HarborSimulation.IsHirePending for the ticket desk. While paused and queued show “Hire queued · resumes with play” at the desk without a click target. Keep the existing Staff row. A disabled purchase can also mean insufficient funds. Never infer a hire from that state. Verify the hint clears on resume, refusal and reset. The first successful payment and the next guest’s service start must occur in that order, even within the same tick.

In Staff, show “Queued” while the session confirms a pending hire. Use “Hired” only after StaffHired settles payment. On refusal clear the pending label and refresh the actual reason. Closing the panel leaves accepted commands intact.

### Building a dock

**D-060 · Owner decision, 26 December.** Start Tinbell in planning. At every shore the player chooses the positions of all operational stands, including the first ticket desk, Information, shops, services and later additions. Keep the land, entrance stairs, protected walking lanes, berth access and sailing routes fixed. Extend usable floor within the existing eastward expansion rules. Freeform coastline construction remains undecided.

Include Ticket and Information at no extra charge. Let the player place either first, rotate, try another position and cancel without consuming equipment. Keep starter shop access, stock and recovery available. Offer layout suggestions only on request and validate them like hand placements. Show missing services and unreachable fronts. Allow an incomplete plan, but open only after all required services and clear paths are confirmed. Keep a valid starter arrangement possible without buying anything else. Show the difference between placing included equipment, adding a new stand and moving an existing one.

Ownership, opening and the first paid transfer are distinct. Opening starts one local arrival schedule. The first settled nonempty transfer qualifies the shore for progression. Never wait for a delivery to begin arrivals. Do not start traffic on an incomplete site. Existing open harbors keep operating while another is planned. Retain the trial staffing entitlement on purchased shores separately from placement.

**Partner implementation gap.** Em HallLayout.ForHarbor builds from HarborPlanBuilder.StartingFixtures and catalog placements. The Tinbell startsAt entries relocate tea and snack. Move replaces an existing ID. These paths do not grant, place from inventory or create new instances. Provide persistent site state, stable stand IDs, included inventory, preview and cancel, validated confirmation, expansion and explicit opening. Keep this data separate from decorative structures. Current Em content defines only Tinbell.

#### Choosing dock furniture

**Owner request, 27 December.** At all five shores, let players choose furniture and decorations while building their dock. Keep the starter pier usable without decoration.

**Proposed Build choices.** Show options when the player selects an item in Build. A bench style changes the look of the same working bench. Keep its footprint, usable fronts, four places and current reservations. A family of two uses two places. A separate flower box, lantern or sign would occupy space without providing seats, service or bonuses. These examples await visual selection. No prices, currency or unlock rules are specified.

Preview the whole footprint, facing and access before placing or moving. Rotate and try another spot. Keep the original in use until confirmation. Cancel restores the prior selection and leaves the dock, inventory and wallet unchanged. Recheck at confirmation. If the item would block a stair, protected lane, service front, seat approach, queue, boarding path, ferry turn, view or click target, point to the conflict and keep the preview editable. Stay on buildable floor and clear of fixed landmarks and passengers.

Keep one stable instance ID through moves, appearance changes, packing and restoration. Save the shore, function, appearance, cell, turn and placed or stored state separately. Offer removal to storage and restore the same item once. If occupied seating cannot transfer safely, keep it in place and explain when to retry. On reload or expansion recheck access. Recover an invalid placement as an editable draft without losing the item or charging again.

**Implementation gap.** Tinbell can move existing benches. Its waiting rules grant seats by fixture type even though the catalog calls the bench decoration. Give purely decorative pieces a separate type. New items, style selection and restoration still need [furniture checks](14_Quality_Assurance/QA_AND_TESTING_PLAN.md#dock-furniture-checks).

### Investment

1. Buying a site grants one berth, ferry and starter inventory in a single transaction. No stand is placed automatically. Reject invalid or repeated purchases without another charge or grant. See [building a dock](#building-a-dock).

   **Check each entrance before choosing defaults.** In 24 diagnostic layouts (three widths and eight assumed approaches), the old tea service front was unreachable. Copying Tinbell to Gull puts shops on blocked cells (3,3) and (8,3). Row 4 cuts access to both benches. For comparison only, use orientation 0, ticket (6,2), tea and snack (1,3) and (9,3) at Gull and (2,3) and (8,3) elsewhere. These passed 24 grid checks without crossing the boarding tile early. Walk the real stairs and inspect both queues, the first clerk, Information, benches and the ferry approach in traffic at every width before choosing a layout.

   **Stress the queues before moving the desk.** Keep the current layout as a diagnostic control. Double Tinbell arrivals, hire ticket and information clerks at tick 0 and inspect ticks 516–536. At (6,2) facing 0, ticket position three and the gate head came within 0.559 units against a combined radius of 0.8. The default avoided that pair. At fourfold demand, compare Lantern east (9,7) with west at tick 49. The assumed east approach offered four slots for eight parties, west 24 slots. Check Gull east (10,7) for entrance offsets 0, 1, 2, 0. Inspect the turn toward the entrance and overflow at the last slot in the Player. These are diagnostic projections.

   **Check shared water.** Keep the twelve scenic crossings as a control. With live Tinbell, pause the outbound hull near XZ (−117.7, −74.3) and check scenic Slate near 121.5 seconds of its 240-second cycle. Repeat inbound. If both clocks freeze, vary start delay and speed. Compare hulls and future expansion clearance in the Player before changing any route. Keep payment and travel timing intact.
2. Show the quote, equipment, local demand estimate and trip time before purchase. Allow any closed dock once the displayed funding and service conditions are met. Never require offerings from a closed shore. No operation counter. Keep optional guidance separate from purchase eligibility.
3. Preview construction on the 12×8 local floor. Preserve fixed parcels and blocked cells, east growth to 14 and 16 columns, service access and a walkable path to every active gate and berth. Reject a move into occupied space. Explain why and leave the old layout intact.
4. Upgrades change one measured constraint at a time. Desks shorten future service jobs. A berth adds a simultaneous docking slot. A vessel adds a sailing. Seat changes start with the next loading visit. A stock runner moves existing items only. An upgrade can improve revenue only if there is demand.

### One trip

| Phase | Exit condition and effect |
|---|---|
| Arrive | Generate local parties from a continuing time stream. Carry excess waiting demand forward. Do not reset people when the camera moves. |
| Serve | Register and ticket the party. Skip unaffordable or unavailable optional goods. Remove one unit of stock and credit each completed sale exactly once. |
| Queue | Use reachable gates and the actual walk to a berthed vessel. Keep parties intact. Reserve seats in stable arrival order. Never generate a party larger than that dock’s largest vessel. Keep a missed party for the next suitable boat. |
| Load | Start a maximum dwell timer at docking. Close admission when full or time expires. At Tinbell, close boarding early if someone is aboard and the next whole party cannot fit. Keep that party first for the next suitable sailing. If empty after timeout, wait for the first eligible party. Count reservations against seats. Finish every reserved boarding before release. If a route breaks, release invalid reservations and return affected parties to the queue once. |
| Sail | Release the berth only after boarding finishes. Follow the route from the actual stair to the central transfer point. The simulation owns timing, even without rendered models. Presentation samples the same progress. |
| Transfer | Mark the trip delivered once. Credit the origin shore’s offering per soul and empty the manifest in one transaction. The Reaper can receive several boats together. Animation events never award money. |
| Return | Travel back to the home dock empty. Claim one free berth or wait offshore in arrival order. Repeat automatically. |

### Check the trip at each shore

The wide world at e62e992 has these drawn routes. Follow the ferry from the boarding stair along every named segment to the lantern at X 51, Z −101. Check the empty trip home too.

| Starting lane | Shared segments in order | Approximate drawn length after smoothing |
| --- | --- | ---: |
| Tinbell Pier | West passage | 512 |
| Slate Steps | West passage | 607 |
| Gull Market | North passage → East passage | 602 |
| Driftwood Quay | North passage → East passage | 491 |
| Lantern Harbor | East passage | 513 |

Check joins at West (−126, −65), North (97, 100) and East (102, −29) in X and Z. These lengths exclude stairs, castoff and turns. Driftwood has the shortest drawn approach. Test its intended long return separately. Keep fares and travel times independent of the drawing.

Only Tinbell was bound in the playable scene. In 15 diagnostic runs with borrowed Tinbell traffic each orientation delivered 29 people in ten minutes, even with entrance and boarding swapped. A delivery total cannot verify a port.

1. Trace a passenger from land through both manual and staffed service to the correct waterside stair. Tinbell goes from (6,7) to (5,0). Check each other port against its own geography. Exercise both Lantern approaches separately. Two gate markers do not establish two working routes or two ferries.
2. Remove each middle and final segment in a test fixture, then reverse one segment. Each broken chain should fail validation. SailingRoute can skip missing lines and bridge a gap of about 129 units if North passage is absent. Check opposing traffic, turns and larger hulls along both legs.
3. When a port opens, replace only its scenic stand-ins. Inspect Slate’s starting fixtures, passengers, transport and reflection, and the quayside visitors at Gull, Driftwood and Lantern. Check the matching underway crossing for each. Verify one live ferry and reflection per vessel, with the original architecture and seven unrelated crossings intact. Repeat off camera, after reload and after pier expansion.

### Passenger colours from cabin to lantern

**D-059 · Approved design, implementation pending.** Each boarding briefly lights a cabin window in that spirit’s colour. The model can disappear behind the door. At the Keeper, one light per passenger streams into the lantern in boarding order. Keep individual hues visible as the stream grows denser. Give a full ferry a stronger final glow. Show a steady total and still lantern with reduced motion.

**Simulation handoff.** Keep an ordered passenger list on the voyage. Capture a read-only copy before clearing the live list. Publish it with the successful transfer receipt in the same transaction. The names below describe the required data. Reuse existing identifiers.

| Scope | Required fields | Rule |
|---|---|---|
| Voyage | `originShoreId`, `vesselId`, `voyageId` | Together identify one crossing. Preserve these and the list in an in-flight save. |
| Each person | `partySerial`, `memberIndex`, `appearanceKey` | One entry per soul, including every family member. Use a stable index within the party. The key must reproduce the boarding colour, including any variant. Two people may share a colour. |
| Receipt | Voyage identity, `transferTick`, `passengerCount`, ordered snapshot | Count must match the list and the settled passenger total for this voyage. Retain the receipt across reload. |

**Presentation handoff.** Resolve the same appearance key at the gangway and the lantern. Keep each arriving ferry’s cue separate even on the same tick. Consume each committed receipt once. Never infer passengers from visible models or changes in the global delivery total. Loading a completed trip must not replay its lights or pay again. Animation cannot block departure, change capacity or award fares.

**Acceptance checks.** With eight aboard and two visible, show eight lights and settle eight fares once. A two-person family gives two entries even if it shares one model. Deliver a second ferry of three on the same tick and verify two distinct streams of eight and three. Reload before transfer and compare colours. Reload after transfer and verify no duplicate cues or payments. An empty return produces neither.

### Economy and reporting

**D-058.** Pay each home shore in its own offerings at transfer. Local upgrades spend local offerings. Major improvements draw from multiple working shores. Ownership and first delivery are separate. Optional lantern actions can help a running harbor. Ignoring them leaves normal service running.

[Implementation table, opening ledger, activity triggers and save cases](05_Economy_and_Balancing/RIVER_BALANCE.md). The playable Tinbell baseline still pays CR. The trial replaces that fare, keeps commerce separate and records operating net per unit over 60 simulated seconds, excluding capital purchases. Use zero mandatory upkeep during calibration.

Show arrivals/minute, souls delivered/minute, longest wait, seat occupancy, berth utilization, round-trip time and operating net by harbor. A boat carrying eight every 60 seconds can serve at most eight per minute. At twelve arrivals per minute the backlog grows by four even with perfect service. A half-empty boat next to a long ticket line points to a different problem.

The Lantern Lines planner explores perk choices. Milestone thresholds, mastery bonuses, perk reset windows and costs need a fresh continuous-time balance pass. Do not drive unlocks from legacy scenario results. The network stays playable after buying all five docks.

### Persistence and acceptance

Persist version, simulation tick, speed, random stream, pending orders, command receipts, per-unit ledgers, offering balances, operational flags, activity receipts and timers, upgrades, ownership, local layouts, queues, service progress, inventory, reservations, ferry IDs, home berths, manifests, trip IDs, phase progress and transfer receipts. Preserve pre-river saves. Use a separate version until migration is tested.

- Run two docks at once. Buy the second while the first boat is out. Spam confirmation, try insufficient funds and load a pending purchase. Expect one debit and a complete unplaced kit. Build and open the second dock before expecting traffic.
- Pause mid-boarding. Verify no progress. Repeat identical commands at identical ticks for all speeds and with the camera away. Compare balances, queue order, stock, reservations and trip phases.
- Exercise an empty boat, a full boat, simultaneous arrivals and two vessels competing for one berth. Confirm no split parties, overlapping berth claims or passenger chasing a moving boat. Check Slate’s pool and stair in the rendered scene.
- Save before and after transfer. Reload twice. Every soul must appear in exactly one place across waiting, service, boarding, aboard and delivered. Check that the fare posts once and the empty ferry returns.
- Test upgrades during a trip, both expansion widths, reduced motion and a distant camera. The same service must run when the Reaper, particles and detailed shore models are absent.

## Design references

The [Anno Union construction example](https://www.anno-union.com/x-marks-the-spot/) informed free previews. [Game Update 4](https://www.anno-union.com/updates/game-update-4-july-30-2019/) discusses overview zoom, ship filtering and using free piers. [Game Update 7](https://www.anno-union.com/updates/game-update-7-march-24-2020/) covers reflecting bonuses in statistics. [Factorio’s remote view](https://factorio.com/blog/post/fff-380) informed direct interaction from the map. The fare model, prices and progression proposed here are original design hypotheses.
