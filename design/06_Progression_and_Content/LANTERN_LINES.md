# Lantern Lines · the harbor perk tree

> **Current design · D-058** — Keep the six branches in the planner only. No live point grants, reset timers, shift bonuses or direct wallet grants. Test first delivery per shore as a one-time milestone. Restoring a save or changing speed cannot retrigger it. No perk may bypass a mixed quote. [Implementation table and examples](../05_Economy_and_Balancing/RIVER_BALANCE.md) · [Real-time rules](../REALTIME_RIVER.md). Earlier shift rules below are historical.

## Previous design reference

**D-052 · Design target for the full game.** The website lets you try allocations. The Unity simulation, save format and economy model still use the earlier baseline. All timings and thresholds below need playtesting.

Imagine the bell goes and two people are still at the ticket counter. You can hire a specialist to get families through faster. Or you can save time from a quiet opening and spend it on a last-second rescue. Either way, the next report should show who caught the boat and what it cost someone else.

## Earning a build

- Each distinct campaign operation cleared at 60% or better lights one lantern and grants one point. The first choice comes after First Whistle. No purchase, timer or income requirement.
- Earn one extra point per terminal the first time three different operations there have mastery (95% on time). The third mastery can be a practice replay. A perfect first clear can trigger both awards. Derive points from unique clear and mastery flags, including old saves. Never increment a separate lifetime counter.
- There are five terminals with six operations each, so a player has 6–7 points after Tinbell, 18–21 after Gull and 30–35 after Lantern. Every node costs one point, has one rank and works across the network unless its text limits it. There are 60 choices. You cannot own everything at once.
- No points for failure, repeated claims, contracts, challenges, free play or Charter results. Points cannot turn into Credits, stock, Trust or achievements. Existing research still buys permanent equipment and policies. Perks change how you use what you have. They never supply a missing fixture.
- Change your build for free between operations. Preview every dependent refund, confirm together and keep unrelated picks. Save three named builds per campaign. Switching validates every selection and previews any missing local assignments. Nothing changes during a run, including pause or retry resume. A fresh retry returns to planning.
- Campaign and Network Cycles use the active build. Lock it for all five Charter slots when an attempt starts, including reloads. Rebuild between attempts. Challenges, bounded free play and reference comparisons use a blank build. No new gate on the 60% path.

## Reading the tree

Every line starts at its first lantern. Both sides can be learned. The middle connection rewards taking both routes. Each line ends with two mutually exclusive specialties. You can go straight down one side to a specialty for five points. The connection is optional. The clear gates count distinct campaign operations across all terminals, regardless of mastery.

```text
                    1                   1 clear
               /         \
              2           3             4 clears
              |           |
              4           5             8 clears
              | \       / |
              6  \     /  7            13 clears
              |     8     |            19 clears, needs 4 and 5
              9    OR    10            24 clears, choose one end
```

The suffix is the position in this diagram. Lines are independent. In the tables, a job means one service for the whole party. A group has at least two people. A solo traveler has one.

### Ticket Hall

Who gets through the desk fastest? Build around families or a steady stream of solo travelers.

| ID | Perk | Effect |
|---|---|---|
| T1 | Ink Ready | The first ticket job at each desk takes 1 second less. |
| T2 | Family Fare | Parties of two or more save 1 second on ticketing. |
| T3 | Single File | Solo travelers save half a second on ticketing. |
| T4 | One Signature | After ticketing a family, the next solo job at that desk saves 1 second. |
| T5 | Next Please | A solo ticket job starting immediately after another solo job saves 1 extra second. |
| T6 | Room for Everyone | Parties of two or more will wait 5 extra seconds for tickets. |
| T7 | Quick Change | After three solo ticket jobs in a row at one desk, its next ticket job takes 2 seconds less. Then restart the count. |
| T8 | Any Size | Switching between a solo ticket and a group ticket at one desk saves 1 second on the new job. |
| T9 | Family Counter | Pick one desk. Group ticket jobs there take 25% less time, but solo tickets take 1 second longer. |
| T10 | Express Window | Pick one desk. Solo tickets take 30% less time there, but group tickets take 2 seconds longer. |

### Wayfinding

Make a compact hall hum, or turn the long walk across an expanded pier into a strength.

| ID | Perk | Effect |
|---|---|---|
| W1 | Chalk Arrows | Each party saves a quarter second on its first walking step. |
| W2 | Near at Hand | On walks of up to 3 cells, save a quarter second on the final step. |
| W3 | Long Arcade | On walks of 6 cells or more, save a quarter second on steps 4 to 6. |
| W4 | Straight Through | On a straight walk of 2 or 3 cells, save another quarter second on each step. |
| W5 | Brass Inlay | On a walk of 8 or more cells, save half a second on step 7 and again on step 8. |
| W6 | Hand to Hand | If the walk from information to ticketing is 3 cells or shorter, ticketing takes 1 second less. |
| W7 | Storm Lanterns | On each of the first 4 exposed steps in rain, cancel up to half a second of rain delay. |
| W8 | Turning Point | The first step after a turn on each walk takes half a second less. |
| W9 | Pocket Station | If every walk to a mandatory service was 3 cells or shorter, save 1 second at the last mandatory service. Requires at least one walk. |
| W10 | Night Promenade | Mark one row or column. Save half a second on each of the first 5 steps along it per party. |

### Night Market

Do you serve a rush of tea and cakes, or give parcel customers a reason to take the detour?

| ID | Perk | Effect |
|---|---|---|
| M1 | Shutters Up | The first optional sale job at each stall takes 1 second less. |
| M2 | Hot Kettle | Tea takes half a second less to serve. |
| M3 | Wrapping Bench | Parcels take 1 second less to handle. |
| M4 | Baker’s Tray | Oat Cakes take 1 second less to serve. |
| M5 | String and Seal | Two parcel jobs in a row at the same stall save another 1 second on the second job. |
| M6 | Regulars | After a tea or cake sale, the next tea or cake job at that stall saves half a second if it starts within 5 seconds. |
| M7 | Claim Ticket | Parcel customers wait 4 extra seconds at the parcel counter. |
| M8 | Mixed Basket | Sell two different goods in one shift. The next 3 sales each take 1 second less. Once per shift. |
| M9 | House Special | Pick tea or cakes before the shift. That good takes 35% less time to serve. The other takes 1 second longer. |
| M10 | Send It Ahead | Each parcel sale banks a stamp. Spend 2 stamps automatically to halve the next parcel job. Stamps expire at shift end. |

### Dispatch

Spend your limited calls on one close rescue or use them to ease the pressure on everyone behind.

| ID | Perk | Effect |
|---|---|---|
| D1 | Clear Signal | The first party you successfully call or reroute saves 1 second on its next mandatory job. |
| D2 | Hold the Line | A Priority Call gives its target 3 more seconds of patience in its current queue. Once per visit. |
| D3 | Fresh Directions | A rerouted party saves half a second on each of the first 2 steps of its new walk. |
| D4 | Make Room | The first party displaced by a Priority Call gets 4 more seconds of patience for that visit. |
| D5 | Spare Hands | A rerouted party saves 1 second on service at the new provider. |
| D6 | Apology Slip | Each party overtaken by a Priority Call saves half a second when served in that queue. Once per visit. |
| D7 | Follow Me | Reroute two parties together and both save another 1 second on their next service at the destination. |
| D8 | Two Flags | Use both order types in one shift. The first mandatory job to start after the second type saves 2 seconds. |
| D9 | Last Call | The first Priority Call within 20 seconds of its target’s departure cuts that queued job by 35%. |
| D10 | Relief Crew | After the first successful Reroute from a service queue, the next 3 jobs at the original provider each save 1 second. |

### Bell Tower

Protect the people who arrived early or build around the final scramble to board.

| ID | Perk | Effect |
|---|---|---|
| B1 | Welcome Bell | The first party to join each mandatory queue gains 3 seconds of patience for that visit. |
| B2 | Opening Hour | Mandatory jobs starting in the first 30 seconds take half a second less. |
| B3 | Closing Hour | Mandatory jobs starting with 30 seconds or less until the party’s departure take half a second less. |
| B4 | Early Birds | Parties arriving in the first 15 seconds save a quarter second on each of their first 4 steps. |
| B5 | Watch the Clock | A party entering its final mandatory queue within 25 seconds of departure gains 5 seconds of patience there. |
| B6 | Head Start | Each desk’s first mandatory job starting in the first 30 seconds saves another 1 second. |
| B7 | Run for It | When a gate walk starts within 15 seconds of departure, save half a second on its first 3 steps. |
| B8 | Second Chime | Finish a mandatory job in the first 30 seconds to bank 2 seconds off that provider’s first mandatory job in the last 30 seconds before a departure. Store one charge. |
| B9 | Dawn Chorus | For the first 20 seconds, mandatory jobs take 25% less time. For the next 20 seconds they take 1 second longer. |
| B10 | Midnight Bell | Bank half a second per mandatory job finished in the first 30 seconds, up to 6 seconds. Spend it once on the first mandatory job starting within 15 seconds of departure with time banked. |

### Lamplighters

Keep one busy counter moving or spread experienced staff across the network.

| ID | Perk | Effect |
|---|---|---|
| L1 | Fresh Wick | After waiting 8 seconds for a mandatory service, a party saves half a second on that job. |
| L2 | Old Hands | Pick one mandatory provider. Its first 3 jobs save half a second each. |
| L3 | Friendly Faces | Every party gains 2 seconds of patience at its first mandatory queue. |
| L4 | Familiar Faces | Your chosen provider saves 1 second on every fourth mandatory job. |
| L5 | Passing Notes | A party leaving information saves half a second on its next ticket job. |
| L6 | Keeper’s Key | Every time the chosen provider clears its overflow, bank 2 seconds off its next mandatory job. Store one charge. |
| L7 | Traveling Crew | At Automated terminals, the first mandatory job at each provider saves 1 second. |
| L8 | Spare Lantern | The first party to enter mandatory overflow at each terminal gains 6 seconds of patience for that visit. |
| L9 | Resident Keeper | At the Focus terminal, your chosen provider takes 25% less time on mandatory jobs. Other mandatory providers there add half a second per job. |
| L10 | Circuit Riders | At each Automated terminal, the first 4 mandatory jobs take 20% less time. The first 2 at Focus take 1 second longer when any remote runs. |

## Builds worth trying

- **Tinbell, six clear points.** T1, T2, T3, W1, B1, D1. Test the next shift with a mix of families and solo travelers. Look for an earlier start at the gate. If everyone is still waiting for tickets, moving the desk may help more than cutting the last step.
- **Gull, eighteen points.** M1–M7, W1–W5, T1, T3, T5, B1, B3, B5. Put the market close to the route and check whether extra completed sales are costing boardings. Try swapping the parcel side for Dispatch on a tea-heavy shift.
- **Lantern, thirty points.** B1–B8 plus B10, D1–D8 plus D9, W1–W8 plus W10, L1–L3. Mark the long walk and bank time for a late arrival. For a network alternative, refund D1 and its eight dependents, take L4–L8 and L10, then T1, T3 and T5. Compare the focus loss against remote gains across all five stops. Both builds fit without mastery.
- **A close call.** With other modifiers held constant, eight early completions put four seconds in Midnight Bell. A six-second ticket job starting five seconds before departure now takes three seconds after the half-duration floor. With a one-second walk and a free gate spot, the traveler makes it with a second left. A full gate still means a miss. Show the clipped second in the report.

## Resolution rules for the partner

1. Keep the existing event order, accessibility checks, queue legality, gate limits, forecast horizon and claim IDs. Apply the same pure modifiers in previews and live resolution. Simulate an order’s perks inside its candidate forecast before testing the existing acceptance rules. Rejection changes nothing. No new live commands or mid-shift edits.
2. Use quarter-second ticks. Apply existing equipment, weather and research first. For positive service durations, multiply all relevant duration factors together, then add penalties and subtract flat savings once per job. Round up once to ticks. Clamp to at least half the pre-perk duration rounded up and at least one tick. Zero stays zero. Walking savings apply per legal step after weather, with a one-tick floor. Never remove a cell. Limit total extra patience to eight seconds per queue visit. Apply on admission to the approach, including overflow, or at a valid order before expiry. Never revive an expired visit.
3. For each stop, reset counters, banks, stamps and next-job effects at shift start. Never pool them across stops. Consume eligible charges at job start even if the floor clips the saving. Use actual completions for earned charges and actual starts for streaks. A shift’s first 30 seconds means ticks 0–119. A final window includes its stated boundary up to the party’s own effective cutoff. Use stable event sequence for ties. Focus means the local campaign stop or the selected network stop. Standby earns and triggers nothing.
4. A walk is one uninterrupted route leg between objectives. Recompute it on a successful reroute. Count turns within the leg. A marked lane requires both step endpoints on it. For Pocket Station count the planned legs to mandatory services including the current one. A desk streak ends on a different job there. For T4 the very next job must be solo. T7 consumes its bonus on job four and restarts counting with job five. For B10, bank once per terminal and spend on the first qualifying start with a positive balance, then close the bank. B8 uses the job’s own cutoff. For D2, D4 and D6, repeated moves cannot reapply the same perk to the same visit. D1 marks one party in stable selection order. D7 requires a two-party Reroute. Each benefit expires on changing destination. Gate-only orders get no service savings there.
5. Assign desks, goods and lanes in Plan per terminal using stable IDs. Highlight eligible targets and preview inactive perks. A sold fixture clears its assignment with a warning. A missing target grants no bonus or penalty. No free inventory, altered sale prices, extra gate places, bonus orders or automatic purchases.
6. Version the save before implementation. Store stable perk IDs, assignments, presets and the frozen attempt snapshot. Checkpoint the pending effects, remaining counters, timing, streaks and claims needed for identical replay. Recompute entitlement on load. Reject duplicate IDs, impossible parents, conflicting specialties and overspend. Preserve the last good save and offer recovery. Migrate old campaigns with unspent points and no automatic selections. Keep earlier historical scores tagged by ruleset.

## What players should see and hear

Open the tree from the report or planning desk. Six lines leave the harbor lantern. Light each purchased stop with a short bell note and show the remaining points. Keep the next reachable choice, its exact condition, its trade-off and a refund preview readable at 200% text size. Support keyboard and controller traversal, labels alongside color and a still, silent alternative. A player can bank a point and go straight to the next shift.

During a shift, show a small charge count by the relevant clock, stall or desk. On use, briefly show the actual time saved. The report lists activations, clipped savings, penalties and unused perks. Only attribute a rescued boarding to a perk after a matched replay without that perk confirms it. Never add up overlapping time savings and call them people rescued.

## What would make us change it

- Test blank, narrow and mixed builds on the same recorded inputs at all five terminals, both expansions, all contracts and the Charter. Check same-tick expiry, full gates, no-stock runs, both order types, idle remotes, invalid plans, reloads and all simulation speeds. Compare boarding, wait, abandonment, sales and margin. Require exact replay parity and no repeated awards.
- Before balancing, prove each node can actually trigger with authored content and legal equipment. Measure activation by operation. Move or replace any dead choice. Verify the blank build remains viable. Reduce a branch if it wins both boardings and net income in every matched scenario.
- Observe first-time players after Tinbell, Gull and Lantern. Ask them to predict an effect and change a build after a miss. If fewer than four of six can explain the result unaided, revise the report and choices before adding nodes. If most copy one build and ignore later unlocks, revise the trade-offs. Compare voluntary return to a later session with a research-only version before claiming a retention benefit.
