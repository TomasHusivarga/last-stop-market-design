# Campaign Economy Budget Envelope

**Evidence class:** deterministic ledger arithmetic from authored passenger counts and explicit assumed boarding percentages. This is not a route/queue simulation, balance proof, player result, or fun test.

- Campaign input: 5 terminals, 30 operations, 489 authored individual travelers.
- Scenario labels are analyst-set campaign-wide boarding assumptions, not measured player cohorts.
- Reward model: 2 CR per newly paid on-time person, 12 CR per first clear, 1 TR per first clear, and 1 TR once per wave at 95%.
- Concession sales, stock purchases, retry recovery, upgrade spending, and fixture salvage are excluded from the comparison table below.

## One-attempt campaign envelopes

| Labeled ledger scenario | Assumed on-time rate | Waves reached | Boarded people | First clears | Fare CR | Clear-bonus CR | Ending CR before optional purchases/stock | Trust |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| stalled | 50% | 2 | 4 | 1 | 8 | 12 | 140 | 1 |
| clear-floor | 60% | 30 | 306 | 30 | 612 | 360 | 1092 | 30 |
| casual | 75% | 30 | 375 | 30 | 750 | 360 | 1230 | 31 |
| average | 90% | 30 | 452 | 30 | 904 | 360 | 1384 | 37 |
| efficient | 95% | 30 | 478 | 30 | 956 | 360 | 1436 | 60 |
| mastery | 100% | 30 | 489 | 30 | 978 | 360 | 1458 | 60 |

At 50%, the sequence stops at the first uncleared operation (TINBELL_02); small waves can still pass because whole-person rounding may lift their actual rate above 60%. This is one attempt only, with no retry or player-improvement model.

## Trust gate reachability

With one first-clear Trust per authored operation, thresholds 3, 6, 8, 12, 14, 18, and 22 are reached after the same-numbered successful clear. Parcel Locker is available at 12 TR, after the first 12 campaign clears and before GULL_01 (campaign wave 13), where the parcel lesson begins. The 40-Trust Regional Signal Network additionally requires LANTERN_06_CLEARED, so it remains an optional endgame capability. The 60-Trust cap is reached only if every operation is cleared and every operation also earns its one-time 95% Trust bonus.

## Early optional-purchase affordability

The following ledger assumes minimum whole-person counts for a 60% clear, no stock orders, and the purchases listed. It checks cash and Trust only; it does not claim either fixture improves the route or causes the assumed result.

| Checkpoint | Cash before purchase | Planned purchase | Cost | Cash after | Affordable |
|---|---:|---|---:|---:|---|
| After TINBELL_01 | 136 | Queue Rails | 75 | 61 | True |
| After TINBELL_03 | 99 | Ticket Kiosk | 90 | 9 | True |

## Small Grant setup reserve

- Starting Credits are 120; the permitted Self-Service Ticket Kiosk purchase costs 90 CR and leaves 30 CR. The authored minimum after setup is 30 CR, so the purchase is allowed, affordable, and meets the reserve (`True`).
- The challenge's 80% on-time requirement and actual shift outcome are not tested by this arithmetic check.

## Transaction and resource-bound checks

These are ledger checks against the declared transaction rules, not runtime exploits or game implementation tests.

- **Worked failed attempt:** buy two snacks for 10 CR; five previously unpaid boarders add 10 CR and two unique snack requests add 22 CR, ending at 142 CR. The attempt does not clear (5/10).
- **Retry idempotency assumption:** replaying those same person/request IDs adds no fare or sale and consumes no second crate; cash stays 142 CR. One new boarder adds 2 CR, and reaching 6/10 then awards 12 CR and 1 TR, ending at 156 CR. Configured sale/stock claim-scope check = `True`; runtime persistence is not implemented or validated here.
- **Stock caps:** start with 6 crates. Buying 18 snack crates costs 90 CR, leaves 30 CR, and fills the 24-crate total-owned cap; further purchases are blocked. The warehouse's separate location cap is 24 crates. Allocating any of this stock to terminal stores does not change the global total; each terminal's stock and par levels remain inside the same cap.
- **No debt / offline / replay:** debt allowed = `False`; at 0 CR, a 5-CR snack order is rejected by the no-debt rule (`True`). Offline progress enabled = `False` (0 CR and 0 TR per offline second); cleared-wave replay policy = `practice_no_fare_sale_stock_or_first_clear_rewards; may claim still-unclaimed mastery Trust once`. These data settings prevent configured rewards from those sources; they are not runtime enforcement checks.
- **Trust reward cap:** configured maximum is 60 TR; maximum calculation is 60 TR (1 per first clear × 30 plus 1 per mastery result × 30). Mastery bonus once-per-wave setting = `True`; claim scope = `once per cleared authored wave when the player first reaches mastery; recoverable on practice replay and never repeatable`.

## Stock margin facts

| Good | Wholesale | Sale | Net if sold |
|---|---:|---:|---:|
| Harbor Tea | 4 CR | 9 CR | 5 CR |
| Oat Cakes | 5 CR | 11 CR | 6 CR |
| Parcel Pickup | 6 CR | 13 CR | 7 CR |

Net margin is a fact of the listed item prices; total campaign concession demand and optimal stock choices have not been simulated here.

## Limits and next technical validation

This budget harness assumes a boarding percentage per wave rather than deriving boarding from paths, queues, services, gates, layouts, player commands, or automation. It cannot establish that the percentage is achievable. It does establish fare/clear arithmetic under the stated assumptions, Trust-gate timing for a sequence of first clears, early purchase affordability, and example transaction arithmetic. It does not validate route feasibility, overall balance, fun, player performance, or runtime anti-exploit enforcement.

Before implementation, add the deterministic shift simulator described in [Simulation and Validation](../../12_Simulation_and_Validation/SIMULATION_AND_AUTOMATION.md), then replace these percentage inputs with event outcomes from actual passenger paths and service queues. Human play and commercial tests remain separate evidence gates.
