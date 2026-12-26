# Tinbell to the second shore

[Back to the river](../REALTIME_RIVER.md) · [Player guide](https://tomashusivarga.github.io/last-stop-market-design/#plan)

**D-058, selected.** Each shore has its own offerings. Spend them locally or combine offerings from several working harbors for major improvements. Players can earn more by getting involved while their staff keep working. They can also leave the river running without doing the optional activities.

**Read the columns separately.** The current build pays credits. The proposed replacement pays offerings instead. All amounts, prices, gates and activities in the trial are adjustable. Do not combine the two fare systems.

## Building before trade

[D-060](../REALTIME_RIVER.md#building-a-dock) separates site purchase from opening. Include the starter stands without a second debit. Reserve nothing for a cancelled preview. Keep commercial stock, access to the first shops and supplier recovery intact. Confirm additions and expansion separately from moves. Do not charge a new stand price for moving existing equipment. No new prices are set here. Start the arrival clock on valid opening.

**Check the whole footprint.** Of the 224 Ticket Desk moves accepted by Em at Tinbell, 170 fit the buildable floor, 34 start outside it and 20 spill beyond it. For Tea the corresponding counts are 175, 29 and 20 of 224. For Snacks they are 176, 29 and 20 of 225. The earlier (4,0) rotation 1 and (10,6) rotation 3 trials touch protected rows 0 and 7 respectively. Keep them as failure cases. Test both cells in every orientation and new wing before checking routes. Reject any cell outside the permitted floor or on an occupied or reserved lane. Recheck access to both entrances and Gate B when active, including on restore. A connected route alone cannot establish legal placement.

**Wings.** Test each shore at widths 14 and 16. In all ten expanded layouts a sideways tea stand at (12,1) or (14,1) with rotation 1 fits. Turning it flat crosses the floor boundary. Two Information posts facing left work, while facing them toward each other cuts access. Keep these as placement checks before committing or restoring a layout.

**Location and demand control.** In two-hour Tinbell simulations with Ticket and Information hired, restock each empty good and serve shops every one or 16 ticks. Three legal tea placements each delivered 415 people. For the first 355 matched parties the mean time from arrival to boarding was 57.83 seconds at (2,3) rotation 0 and 59.07 seconds at (4,2) rotation 2. At (10,5) rotation 3 all 61 sales went to snacks, compared with 30 tea and 31 snack at baseline. Margin on sold items at replacement cost rose from 336 to 366 CR. Track wait, sales by stand and margin together. Test hiring at the zero-demand stand without promising sales or changing prices.

## Tinbell implementation table

| Action | Current Tinbell, fe7e343 | First trial | Trigger and limits |
|---|---|---|---|
| Open | 120 CR, manual desks, four tea and two snacks | Keep 120 commercial CR and zero offerings for comparison | Once per fresh save. No upkeep. Free walking, tickets and boarding |
| Arrive | Every 120 simulated seconds, two commuters at 0, day tripper at 15, transfer at 35, family of two at 60, commuter at 85 | Same schedule | Six parties, seven souls. Keep the family together |
| Serve | E calls the longest waiting eligible party. Ticket service takes 6 s | Keep free manual service | One call per party. No fare at the desk |
| Hire | Ticket 60, information 30, tea 40, snack 40 CR | Pay staff and restock from one shared CR wallet | Open harbor, available funds after reservations. One clerk per counter, paid once next tick. No wages |
| Stock and sell | Tea costs 4 and sells for 9 CR. Snack costs 5 and sells for 11 CR | Keep shop receipts in CR for this test | One crate per sale, limit 24 per good including pending orders. Pay for stock next tick. Consume and credit once on completed service |
| Sail | Eight seats, wait up to 30 s from docking, outbound 45 s, return 45 s | Keep this Tinbell timing for comparison | Leave earlier if full or the next party cannot fit. Never send an empty boat out |
| Deliver | 2 CR per soul | 2 obols per Tinbell soul, zero fare CR | At the lantern only. Return empty, no income |
| Improve locally | No live expansion purchase | Test 40 obols for two more seats on one Tinbell boat, once | Next loading visit. Show recent parties left behind. This costs 20 deliveries and cannot help a half-empty boat |
| Open another shore | Unavailable | Test 420 obols for any second dock. Later purchases cost 140 deliveries from each existing shore | Require all owned docks operational in this trial. Never ask for the new shore’s own currency. No mandatory market purchase |
| Shared improvement | Unavailable | Test one network signal upgrade for 10 deliveries from each operational shore, minimum two | All owned docks working. Reduce future outward legs by 5% once, rounded up to a tick. No change to a trip in progress |

## When the till is empty

Use one shared credit balance for hiring, buying stock and sales across all shores. Keep local offerings for upgrades and expansion. No exchange rate. Otherwise the same 60-unit hire would cost 30 deliveries at Tinbell and only 10 at Lantern. Tickets and information are always free to handle yourself.

Start with 120 CR. Hiring both essential clerks leaves 30. Serve two cups from starting stock to reach 48, hire tea help for 40 and keep 8. Leaving both clerks alone still earns offerings. Without shop service it earns no credits.

Set up the empty-stock recovery test explicitly with 0–3 CR. Selling all four starting teas and both snacks earns 58 CR. After paying all four hires, the balance before any fare is still 120 + 58 − 170 = 8 CR. That ordinary sellout cannot establish the emergency case.

Check ordinary paid alternatives first. A day-tripper who accepts tea or a snack takes a stocked snack before any supplier claim. A snack-only family never consumes emergency tea. Test with 0 CR before the sold-out request is discarded, with a paid restock already on its way, and with an imminent departure. The current Tinbell roster offers one potential tea customer at 15 seconds and every 120 seconds thereafter. Even if all nine qualify, the ninth arrives no earlier than 16:15.

If a real tea customer would go unserved, a supplier can cover that cup. The counter needs zero tea and no incoming tea. Check settled network funds of 0–3 CR before reservations. Lock one eligible request across all shores in stable shore order, keyed by shore, party and service. Anyone can serve it at the normal speed, including the tea clerk. Never hold up a departing passenger.

- On completion settle 9 gross less 4 cost and 1 supplier fee together. The player gets 4 CR, no stock or debt. A paid cup earns 5 after restocking. Repeated depletion earns less.
- Expiry or cancellation releases the lock with no payment. Save the claim and final receipt. Ignore repeat callbacks, including after reload. At 4 CR or more use normal stock. Offer staffed counters an optional one-unit paid reorder at zero stock, using available funds after reservations and next-tick settlement. Never stack pending orders.
- From zero, nine served orders with paid replenishment after the first leave 44 CR. A 40 CR hire still leaves one refill. Without a tea customer or service there is no payout.

**Affordability check.** Simply subtracting fares from the old automatic and active schedules would put them 32 and 6 CR below zero by minute ten. We ran Tinbell again with spending capped at earned shop credits plus starting cash. The test tried hires in ticket, information, tea and snack order, then restocked empty shelves each second after reserving hire costs. With no manual help it stopped at two clerks and 30 CR, yet delivered 410 souls in two hours. With manual help once a second when needed it reached three hires by minute ten and four by minute thirty. Four manual services, 415 deliveries and 303 CR by minute 120. That still leaves long stretches without decisions. Test the optional activities below. This run used existing shop behavior. Supplier service is a separate ledger test.

## Offerings

These are fictional objects inspired by each place. The counts are test values. Store whole units by source harbor, even when two boats arrive on the same tick.

| Stable dock ID | Inspiration | Proposed wallet ID | One soul | Cost of 10 deliveries | Later dock contribution |
|---|---|---|---:|---:|---:|
| tinbell | Greek, worn obols | obol | 2 | 20 | 280 |
| slate-steps | Maya, jade breath bead | jade_bead | 1 | 10 | 140 |
| gull-market | Egyptian, heart scarab | heart_scarab | 1 | 10 | 140 |
| driftwood-quay | Norse, cut silver | silver_fragment | 1 | 10 | 140 |
| lantern-harbor | Japanese, cord of copper coins | copper_coin | 6 | 60 | 840 |

A cord represents six coins, never an extra unit. No exchange rate. A local upgrade spends only its own wallet. A mixed quote lists exact amounts by ID. Display the missing amount or the missing first crossing.

**Construction time and the signal.** In a normal-demand projection using Tinbell traffic at every shore, allowing 180 simulated seconds per purchased site reduces gross deliveries in two hours from 651 to 625 without a signal purchase. Dock three is bought at tick 25778, opens at 26498 and first pays at 26798. The signal becomes affordable again at 27759, a gap of 495.25 seconds from purchase. Keep the quote visible and show which site still needs to open, pay or contribute. Avoid a fixed countdown. At 430 seconds of construction per site the third dock first pays at 28798. At 431 seconds it pays at 28806, past the two-hour mark. These are sensitivity tests, not construction timers.

**Restore before opening.** In the prefunded Slate projection, buy at tick 14928, place Ticket and Information, then reload before opening. Even with a valid layout, a missing berth, vessel or staffing entitlement must leave the site closed with no scheduled delivery, departure or payment. The intact control opens once, has two passengers due at 15228 and settles once. The projection takes layout validity as an input. Run the separate [dock checks](../14_Quality_Assurance/QA_AND_TESTING_PLAN.md#player-built-docks) on the real floor.

**Example.** Thirty Tinbell deliveries grant 60 obols. At 210 deliveries, spend 420 to buy the Slate site with berth, vessel and essential equipment included. The following projection assumes instantaneous placement and opening. In play, measure construction time separately and schedule arrivals from opening. In all 24 projected orders, waiting for the new port to be operational before scheduling arrivals stalled at two owned and only one working. With Tinbell traffic at both shores, the transfer at tick 14928 raises available equivalents from 207 to 214. Commands precede transfers. Debit and open at 14929, then settle at 15229. All 24 projected orders open at ticks 14929, 25058, 35187 and 45316. Only a prefunded fixture can buy at 14928 and settle at 15228. Require integer amounts in the correct currency. Validate every family against the full reservation before accepting a manifest. A valid-looking subset cannot establish completeness. These times are diagnostic. The first nonempty Slate transfer activates its permanent operational flag. An empty trip or a hire cannot do that. Keep every open harbor running off camera. Give a newly purchased port its two essential positions staffed at no extra charge in this projection. After another ten Tinbell deliveries and ten Slate deliveries, the signal costs 20 obols and 10 beads. With only nine beads, keep both balances unchanged.

## One crossing, two ledgers

The current deterministic simulation ran at four ticks per second. Wait for the queue before pressing E, around 10.25 s. Hire at 13 s. On the next step 120 becomes 60 CR. Order tea at 15 s, leaving 56 and five tea. Two commuters depart at 30 s. Serve tea around 35.25 s. The sale leaves four tea and 65 CR. At 75 s the build shows 69 CR. The proposed shared shop trial would show 65 CR and four obols. Neither balance changes on the empty return at 120 s. Ignore the exact frame if the queue or route changes.

For each currency separately, operating net over 60 simulated seconds includes completed revenue minus stock and operating expenses. Keep the hire, construction and upgrades out of that number. Show elapsed time for shorter windows. The example through 75 s totals +9 minus 4 in shop operations, a separate 60 capital debit and four obols in the trial. Never add unlike units.

## Optional play while the docks run

In a two-hour diagnostic with ordinary habits preserved, guiding gave 434 deliveries against 410. With double demand and ten seats the guided run delivered 773 against 777. Track ordinary waits and displaced riders separately. Spare seats on the previous trip do not guarantee room. Sixty desk interventions did not move the ordinary opening time. Share one 120-second cooldown across guide, help and bell. Save the armed choice and never stack benefits.

Trial only. Show an opportunity when the world state makes it useful. No prompt stops service. No rewards from clicking repeatedly, playing an animation or returning to the camera. All timers below use simulation time.

| Moment | Eligibility and input | Ignored | Settlement, limits and saved state |
|---|---|---|---|
| Learn the desk | Someone waiting without a clerk. Press E and preview the next hire | Normal patience applies until staffed | Existing call, no extra reward. Keep queue and current job. Show which job the hire takes over |
| Guide a light | First trial on a quiet operational shore. Recheck room and competing parties at admission. Keep ordinary arrival habits unchanged. | Light drifts away | One extra single traveler enters normal ticketing, at most one per dock per 120 s. Save party ID and cooldown. Only a delivered traveler earns a normal fare |
| Help the clerk | Keep out of the default prompt rotation. Trial only with two waiting at a staffed desk | Clerk works normally | Shorten the next 6 s ticket job to 5 s once. Same 120 s opportunity as guiding. Save the pending job ID. No direct reward |
| Ring the bell | Arm as the ferry approaches a backlog. Consume only on a full departure with another party waiting. Boarding and release share one step, so never delay the boat for input | Standard round trip | Alternative to help or guide. Shorten this outward leg by 3 s. Use only the greater of bell or signal savings. Save trip ID and resulting ticks. Return unchanged |
| Find a keepsake | A passenger offers a clue. Match one drifting item before transfer | Passenger continues without delay | Test one short story and +2 commercial CR on correct match once per 300 s per harbor. Save clue, match receipt and timer. Compare with a generic pickup |
| Light a farewell | Watch a loaded transfer and select the lantern | Souls cross normally | Optional flourish once per trip, no money. Save used trip. No camera takeover |

Test alternating a guided delivery and its keepsake as a two-step combo. On a correct match, hold the lantern glow until the next departure. No stacked payout. Compare a rare story with routine pickups before adding more. Leave merchants disabled until a test proves they cannot bypass a locked shore or create a profitable exchange loop.

### When regular check-ins miss every customer

Keep this as a diagnostic for onboarding. In the two-hour Tinbell proxy, hire both essential clerks at opening and set fares to zero credits to stand in for local offerings. At each visit try to hire tea then snack staff, refill each empty good once and make one eligible manual service call. Start 30 seconds in and check every 60 seconds. Across 120 visits, 410 people reached the lantern but no shop call appeared and cash stayed at 30 credits.

The idle trace first offers tea at ticks 141 through 332 and snack at 854. Every 240-tick interval starting at offsets 110 through 133 misses all eligible windows. Repeat at 236 and 244 ticks. Both find opportunities at every starting offset within two hours. This checks visibility of demand, not guaranteed sales.

Trial a small persistent hint at the relevant stall when trade stalls. Point out where to watch for the next customer. Show Serve only for an eligible request and clear the action on call or expiry. Keep the quiet reminder through the first sale at 39 CR. End it once the hire is affordable after reservations or the stall is staffed. No free credit, demand changes or forced pause.

At offset 120, one extra call during six seconds of observation still left only 39 credits. In a separate two-hour proxy, allowing up to two extra calls during 12 seconds per visit until tea staffing, with one second of reaction time, led to both shop hires in all 240 starting phases. This result does not guarantee a service or a hiring time.

### Regression for calls at expiry

Test with the current fare and both essential clerks hired at opening. Make no further hires or orders. At offset 109 every 240 ticks, 41 calls returned true and were queued, then expired on that same step with no sale. A post-step IsCalled value of false alone cannot identify a refusal. On separate runs, snack service for tinbell:11 starts at 1068 and earns 11 credits, drops at 1069 and is no longer offered at 1070. Check the command result, party, service start, optional request outcome, caption and ledger together.

With no hires, one ticket call at 136 targets tinbell:1. Parties 1 and 2 leave and 3 inherits the call. With calls at 114 and 115, party 2 leaves at 136 and 3 starts when 1 finishes at 138. Omit the second call as a negative control. For consecutive calls starting at ticks 41 through 111 the current order is 1 then 2. At 112 through 135 it is 1 then 3.

Partner acceptance requires binding the pending call to the intended party at that desk, including through save and restore. Keep valid early calls while a counter is busy. Cancel an expired call even when another party is waiting. Never report a successful service, charge twice or silently serve a successor on that input.

### Bell eligibility check

Keep the bell out of introductory hints. In a two-hour trial with the ticket and information clerks hired at opening and no manual help, normal traffic never qualified with either eight or ten seats.

For this trial, inspect the queue 12 simulated seconds before return. Count whole parties in line order. Offer the bell only if they fill the boat exactly and another party is waiting. Never skip or split a family. Recheck at departure. A failed opportunity consumes no cooldown and saves no time. A successful one starts the shared 480-tick cooldown at departure and takes 12 ticks off the outward trip.

At double demand with eight seats, tick 7235 has 50 people waiting. Seven singles precede family 142 and party 147. Only seven board at 7283. A headcount would offer the bell incorrectly. Over two hours the ordered check reduced offers from 41 to 36 with 36 uses, and from 37 to 34 with 34 uses at ten seats. Compare all departure ticks, loads and receipt schedules between trigger variants. Each pair matched in the diagnostic.

## Timing evidence

Two-hour runs of the existing Tinbell simulation, fresh starts, 420 arrivals each. Each row uses the same arrivals and ferry. Manual policies check for one call each second unless specified. No stock orders unless marked. Sales and stock are gross CR. Ending CR includes starting funds and capital. Unresolved travelers remain in service or transit.

| Policy | Delivered | Gave up | Calls | Sales | Stock | Hires | End CR |
|---|---:|---:|---:|---:|---:|---:|---:|
| No input | 0 | 418 | 0 | 0 | 0 | 0 | 120 |
| Manual | 415 | 0 | 426 | 58 | 0 | 0 | 1008 |
| Manual every 15 s | 410 | 4 | 422 | 58 | 0 | 0 | 998 |
| Manual every 35 s | 205 | 209 | 184 | 58 | 0 | 0 | 588 |
| Ticket only, unattended | 354 | 60 | 0 | 0 | 0 | 60 | 768 |
| Ticket plus manual help | 415 | 0 | 66 | 58 | 0 | 60 | 948 |
| Ticket and information, unattended | 410 | 0 | 0 | 0 | 0 | 90 | 850 |
| Manual, reorder at zero | 415 | 0 | 481 | 611 | 258 | 0 | 1303 |
| Both shops and information first, then manual | 415 | 0 | 360 | 58 | 0 | 110 | 898 |

Waiting 35 seconds between calls lost 209 souls. Show the ticket hire before the first commuter runs out of patience. The ticket clerk saved 360 calls against prompt manual service with no financial payback. Against doing nothing it unlocked 354 deliveries. Adding information to an unattended desk saved 60 walkaways, delivered 56 more and gained 82 CR after the 30 CR hire. Restocking added 295 operating CR over manual alone. Starting with shops left just 10 CR but manual service recovered. Keep these prices as controls. Show the next bottleneck before suggesting upgrades.

With both essential clerks, 410 souls crossed on 60 sailings, about 85% of seats. After 10, 30, 60, 90 and 120 minutes they delivered 29, 97, 200, 305 and 410 souls. That gives 58, 194, 400, 610 and 820 obols before spending. At 60 minutes, ten extra delivered wanderers would make 420 rather than 400. A full ferry that displaces ten ordinary travelers adds zero. Count actual extra deliveries.

**How much can guiding help?** On the same schedule, a player who knew which next boat would have room could add at most 3, 9, 22, 37 and 52 deliveries by those checkpoints. This estimate requires a spare seat on both sailings, at least 120 seconds between accepted offers and arrival on the very next boat. It assumes no backlog or displacement and no change to departure times. The second dock could open around 56.2 minutes instead of 62.2. Test whether a six-minute gain feels worth the effort. Never advertise that result as a guaranteed reward.

**Price experiment.** Replaying that trace at each new port as a proxy, every one of the 24 orders can open docks two through five at about 62, 104, 147 and 189 simulated minutes without optional play or local spending. Doubling the intervals still reaches all five. At 1× the second dock starts working near minute 63. Different routes, demand and purchases will change this. These are projections, not measured play sessions.

As a stress test only, adding a separate bonus of 15%, 30%, 50%, 75%, 100% or 200% of each boat’s souls, rounded down per boat, moved dock two to about 56, 50, 44, 38, 32 or 21 minutes. Sustained double and triple rewards skip much of the opening. Start with one guided soul per cycle and compare actual deliveries before adding multipliers.

## Restocking as the ferry returns

Give boarding priority on the docking tick. Accept the stock purchase, but leave a waiting traveler on their original sailing when service and the walk back cannot finish in time. Keep early shopping available. An unattended counter cannot assume a future player action.

For a paired test, hire ticket and information clerks at the start. Serve tea and snacks whenever possible before tick 4800, then stop. Order one tea immediately before step 4800 in one run and before 4801 in another. In the current simulation orders reconsider waiting travelers before the return is processed. With no further service, the first run recalls traveler 57 to the empty counter. They board at 5304 instead of 4824. By 5320 the totals are 71 and 72 delivered respectively.

Repeat at 6240/6241 and 6720/6721. Check no service, immediate manual service, delayed manual service and a staffed counter. Record the recall, sale, boarding, departure and receipt for the same traveler. In the immediate manual control the sale at 4837 and boarding at 4853 preserved the sailing. Check that the corrected docking rule skips the recall even when the counter is staffed. Verify earlier safe orders still sell.

## Would a bigger ferry help?

Show who stayed behind after recent departures and what two extra seats cost. One full boat is weak evidence. A family can be waiting because the remaining seats would split them. Keep families together and show how many people and parties had to wait.

In the Tinbell trial the player could spend 40 obols on two seats or save toward Slate’s 420. The trial took payment at the lantern and added the seats on the next empty return. Times below show when the wallet reached 420, in simulated minutes and seconds.

| Arrivals | Save | Buy as soon as affordable | Peak waiting parties, save → buy |
| --- | ---: | ---: | ---: |
| Seven every 120 seconds | 62:12 | 67:15 | 2 → 3 |
| Seven every 60 seconds | 41:58 | 37:28 | 180 → 51 |

Even two consecutive departures leaving parties behind gave poor advice at normal demand. At a 76-second cycle buying reduced the peak queue from 34 parties to five but delayed Slate by 78.5 seconds. Show actual queues and cost. Leave the choice to the player.

These are two-hour in-memory diagnostics using e62e992 and a trial wallet. The live game still needs the purchase, persistence and second port. For QA, test a family deferred by one seat, repeated capacity pressure, a return while paused and a reload before loading. Check 23, 24 and 25 parties and the stress peaks against the 24 visible positions. The front must stay readable. Reconcile any overflow count against the queue and check for stacked icons before approving a visual treatment.

### Check the longest journeys too

In a separate two-hour trial with both essential clerks hired at opening and normal arrivals, fixing capacity at ten from the start raised deliveries from 410 to 413. For the 410 people delivered in both runs, the 95th percentile from arrival to transfer rose from 192 to 255 seconds. Of 116 family members, 68 arrived later. Match each member by party and position, count only transfers before tick 28800 and report time by passenger profile. Extra seats can change who catches a sailing. Avoid promising faster trips or earlier expansion.

### Network trial

Apply the shared signal once per network. Include later acquisitions and new vessels on future departures. A 180-tick outward leg becomes 171 ticks. Keep the duration of a voyage already underway. Never charge a new shore retroactively or stack the reduction.

In 42 trials each shore ran an independent copy of Tinbell demand. This is a projection. With no signal, buying two extra seats for 40 obols at tick 1741 and applying them at 1920 delayed the second dock from tick 14929 to 16141 at ordinary demand. With double demand, buying at 1440 and applying at 1619 brought it forward from 10080 to 9000. Show recent full departures and parties left behind before offering seats. Avoid promises about unlocking sooner.

**Demand mix control.** In 32 paired two-hour Tinbell projections, double each arrival row independently using mask bits 0 through 4 in catalog order. Hire both essential clerks at opening, give no manual help and set credit fares to zero. Count two obols per delivery. Compare saving with spending 40 on the first affordable command and applying ten seats at the next return. Check the 420 threshold before each step. Buying reached it sooner in 11 pairs and later in 21.

Masks 26 and 28 both produced 660 arrivals, purchase at tick 1555 and application at 1734. Both recorded three waiting-person observations over the last three departures at purchase, possibly counting the same person twice. For 26 the threshold moved from 10603 to 10333 and deliveries from 605 to 652. For 28 it moved from 10219 to 10393 and deliveries from 609 to 651. Keep cost and backlog visible without predicting an opening date.

## Persistence and tests

Use the [running harbor save contract](../11_Technical_Architecture/SAVE_SYSTEM.md) for active play. Check Rates with one manual call at tick 43 and one hire at tick 72. With no other orders the current simulation shows −56 CR at tick 311 and +4 at 312 while the wallet remains at 64. The 60 CR hire has just aged out of the rolling minute. Report it separately as capital. The target operating result at both ticks is +4 CR with current fares, or 0 CR and +4 obols in the offering trial. Check the same values after reload.

Use versioned wallets, owned and operational flags, pending orders, stock, cooldowns, party IDs, trip phase and receipts. Validate the entire manifest and post it with the first-delivery flag, removal of passengers and transfer receipt in a single transaction keyed by shore, vessel and trip. Serialize same-tick changes by stable IDs. Validate the full purchase quote and eligibility again before any debit. Commit every cost and grant together or refuse all. Persist command results, including refusals. A corrected purchase needs a fresh ID. Reload before and after each transaction and replay twice.

Keep a backup of legacy saves. Trial migration keeps documented CR, staff, travelers, stock and ownership, initializes offerings at zero and marks operational only where a prior delivery is provable. Otherwise await the next transfer. Never replay a historical fare. Reject ambiguous in-flight payments and preserve the original save for recovery. No automatic migration until tested.

Check pause and equal command ticks at 1×, 2× and 4×, camera away, simultaneous transfers, rapid confirmation, skipped prompts and depleted funds. The ledger model checks receipt replay, a failed mixed purchase, speed grouping and progression orders. Live multi-dock play, reload, camera parity, active bonuses and the supplier service still need implementation and tests. At 10, 30, 60, 90 and 120 real minutes record simulated time, first hire and payout, next goal understood, longest gap without a decision, queues, occupancy, repeat actions, stops and reasons to return. Drop an activity if it feels mandatory or does nothing useful on repeat.
