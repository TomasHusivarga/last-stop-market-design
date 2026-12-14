"""Calculate campaign reward and upgrade affordability envelopes from authored data."""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any


GAME_SHEET_ROOT = Path(__file__).resolve().parents[2]
CONTENT_PATH = GAME_SHEET_ROOT / "06_Progression_and_Content" / "content_database.json"
ECONOMY_PATH = GAME_SHEET_ROOT / "05_Economy_and_Balancing" / "data" / "economy.json"
REPORT_PATH = GAME_SHEET_ROOT / "05_Economy_and_Balancing" / "simulations" / "campaign_budget_results.md"
BOARDING_SCENARIOS = (
    ("stalled", 50),
    ("clear-floor", 60),
    ("casual", 75),
    ("average", 90),
    ("efficient", 95),
    ("mastery", 100),
)


def load_json(path: Path) -> dict[str, Any]:
    """Load a UTF-8 JSON object from the specified project data file."""
    with path.open("r", encoding="utf-8") as source_file:
        value = json.load(source_file)
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    return value


def people_in_wave(wave: dict[str, Any], party_sizes: dict[str, int]) -> int:
    """Return the number of individual travelers scheduled in an authored wave."""
    return sum(
        arrival["count"] * party_sizes[arrival["profileId"]]
        for arrival in wave["arrivalGroups"]
    )


def ceiling_percent(total: int, percent: int) -> int:
    """Return the whole-person count needed to meet an exact percentage target."""
    return math.ceil(total * percent / 100)


def simulate_single_attempt_envelope(
    terminals: list[dict[str, Any]],
    party_sizes: dict[str, int],
    economy: dict[str, Any],
    boarding_percent: int,
) -> dict[str, Any]:
    """Apply one assumed boarding outcome per wave to test reward arithmetic only."""
    campaign = economy["campaign"]
    credits = economy["limits"]["startingCredits"]
    trust = economy["limits"]["startingTrust"]
    total_people = 0
    boarded_people = 0
    fare_credits = 0
    clear_credits = 0
    clears = 0
    mastery_clears = 0
    progression_stopped_at = ""
    wave_rows: list[dict[str, int | str | bool]] = []

    for terminal in terminals:
        if progression_stopped_at:
            break
        for wave in terminal["waves"]:
            people = people_in_wave(wave, party_sizes)
            boarded = ceiling_percent(people, boarding_percent)
            clear = boarded * 100 >= campaign["clearThresholdPercent"] * people
            fare = boarded * campaign["creditsPerOnTimePerson"]
            first_clear_reward = campaign["firstClearCredits"] if clear else 0
            mastery = clear and boarded * 100 >= campaign["masteryThresholdPercent"] * people
            earned_trust = (campaign["firstClearTrust"] if clear else 0)
            earned_trust += campaign["masteryTrustBonus"] if mastery else 0

            credits = min(economy["limits"]["maximumCredits"], credits + fare + first_clear_reward)
            trust = min(economy["limits"]["maximumTrust"], trust + earned_trust)
            total_people += people
            boarded_people += boarded
            fare_credits += fare
            clear_credits += first_clear_reward
            clears += int(clear)
            mastery_clears += int(mastery)
            wave_rows.append({
                "waveId": wave["id"],
                "people": people,
                "boarded": boarded,
                "fareCredits": fare,
                "clear": clear,
                "clearCredits": first_clear_reward,
                "trustEarned": earned_trust,
            })
            if not clear:
                progression_stopped_at = wave["id"]
                break

    return {
        "boardingPercentAssumption": boarding_percent,
        "totalPeople": total_people,
        "boardedPeople": boarded_people,
        "fareCredits": fare_credits,
        "firstClearCredits": clear_credits,
        "endingCreditsBeforePurchasesAndStock": credits,
        "firstClears": clears,
        "masteryClears": mastery_clears,
        "endingTrust": trust,
        "progressionStoppedAt": progression_stopped_at,
        "waveRows": wave_rows,
    }


def simulate_transaction_checks(economy: dict[str, Any]) -> dict[str, Any]:
    """Calculate example retry, stock-cap, and no-debt ledgers from configured rules."""
    campaign = economy["campaign"]
    limits = economy["limits"]
    goods = {good["id"]: good for good in economy["goods"]}
    starting_stock = sum(economy["startingInventory"].values())
    stock_room = limits["maximumOwnedInventoryCrates"] - starting_stock

    purchase_cost = 2 * goods["snack"]["wholesaleCostCredits"]
    first_attempt = (
        limits["startingCredits"] - purchase_cost
        + 5 * campaign["creditsPerOnTimePerson"]
        + 2 * goods["snack"]["salePriceCredits"]
    )
    retry_same_ids = first_attempt
    retry_one_new_boarder = retry_same_ids + campaign["creditsPerOnTimePerson"]
    retry_clear = retry_one_new_boarder + campaign["firstClearCredits"]

    cap_purchase_cost = stock_room * goods["snack"]["wholesaleCostCredits"]
    cap_purchase_ending_credits = limits["startingCredits"] - cap_purchase_cost

    return {
        "startingStockCrates": starting_stock,
        "warehouseCapacityCrates": limits["warehouseCapacityCrates"],
        "maximumOwnedInventoryCrates": limits["maximumOwnedInventoryCrates"],
        "additionalSnackCratesToCap": stock_room,
        "costToReachCapWithSnacks": cap_purchase_cost,
        "creditsAfterCapPurchase": cap_purchase_ending_credits,
        "stockAtCapBlocksFurtherPurchase": stock_room + starting_stock == limits["maximumOwnedInventoryCrates"],
        "workedFirstAttemptCredits": first_attempt,
        "snackOrderCost": purchase_cost,
        "snackWholesaleCost": goods["snack"]["wholesaleCostCredits"],
        "firstTimeFareCredits": 5 * campaign["creditsPerOnTimePerson"],
        "firstAttemptSaleCredits": 2 * goods["snack"]["salePriceCredits"],
        "sameIdRetryCredits": retry_same_ids,
        "oneNewBoarderRetryCreditsBeforeClear": retry_one_new_boarder,
        "sixOfTenRetryCreditsAfterClear": retry_clear,
        "sameIdRetryNoAdditionalSaleOrStockUse": (
            "once per stable optional-request ID per authored wave" in campaign["saleClaimScope"]
            and "once per stable optional-request ID per authored wave" in campaign["stockConsumptionClaimScope"]
        ),
        "debtAllowed": campaign["debtAllowed"],
        "zeroBalanceSnackOrderRejectedByNoDebtRule": (
            not campaign["debtAllowed"] and goods["snack"]["wholesaleCostCredits"] > 0
        ),
        "masteryBonusOncePerWave": campaign["masteryBonusOncePerWave"],
        "offlineProgressEnabled": economy["offlineProgress"]["enabled"],
        "replayRewardPolicy": campaign["completedWaveReplayPolicy"],
        "maximumTrust": limits["maximumTrust"],
        "computedMaximumTrust": campaign["firstClearTrust"] * campaign["authoredWaveCount"]
            + campaign["masteryTrustBonus"] * campaign["authoredWaveCount"],
    }


def simulate_small_grant_budget_check(
    content: dict[str, Any],
    economy: dict[str, Any],
) -> dict[str, int | bool | str]:
    """Check the challenge's first permitted fixture purchase against its reserve."""
    challenge = next(row for row in content["challengeWaves"] if row["id"] == "small-grant")
    fixture_limit = next(
        (limit for limit in challenge["fixtureInstanceLimits"] if limit["maxInstances"] > 0),
        None,
    )
    fixture_id = fixture_limit["fixtureId"] if fixture_limit else ""
    fixture = next(
        (item for item in economy["fixtures"] if item["id"] == fixture_id),
        None,
    )
    instance_limit = fixture_limit["maxInstances"] if fixture_limit else 0
    fixture_is_locked = fixture_id in challenge["lockedFixtureIds"]
    starting_credits = challenge["startingCredits"]
    purchase_cost = fixture["costCredits"] if fixture else 0
    credits_after_purchase = starting_credits - purchase_cost
    minimum_credits_remaining = challenge["challengeObjective"]["minimumCreditsRemaining"]
    purchase_allowed = bool(fixture) and instance_limit >= 1 and not fixture_is_locked
    purchase_affordable = starting_credits >= purchase_cost

    return {
        "startingCredits": starting_credits,
        "purchaseFixtureId": fixture_id,
        "purchaseFixtureName": fixture["name"] if fixture else "",
        "purchaseCost": purchase_cost,
        "creditsAfterPurchase": credits_after_purchase,
        "minimumCreditsRemaining": minimum_credits_remaining,
        "purchaseAllowed": purchase_allowed,
        "purchaseAffordable": purchase_affordable,
        "reserveMetAfterPurchase": (
            purchase_allowed
            and purchase_affordable
            and credits_after_purchase >= minimum_credits_remaining
        ),
        "onTimePeoplePercent": challenge["challengeObjective"]["onTimePeoplePercent"],
    }


def simulate_early_upgrade_route(
    terminals: list[dict[str, Any]],
    party_sizes: dict[str, int],
    economy: dict[str, Any],
) -> list[dict[str, int | str | bool]]:
    """Check whether two provisional first-act purchases fit the clear-floor ledger."""
    campaign = economy["campaign"]
    credits = economy["limits"]["startingCredits"]
    trust = economy["limits"]["startingTrust"]
    upgrades = {fixture["id"]: fixture for fixture in economy["fixtures"]}
    purchase_plan = {"TINBELL_01": "queue-rails", "TINBELL_03": "ticket-kiosk"}
    rows: list[dict[str, int | str | bool]] = []

    for terminal in terminals:
        for wave in terminal["waves"]:
            people = people_in_wave(wave, party_sizes)
            boarded = ceiling_percent(people, campaign["clearThresholdPercent"])
            earned = boarded * campaign["creditsPerOnTimePerson"] + campaign["firstClearCredits"]
            credits += earned
            trust += campaign["firstClearTrust"]
            purchase_id = purchase_plan.get(wave["id"])
            purchased = False
            purchase_cost = 0
            if purchase_id:
                fixture = upgrades[purchase_id]
                purchase_cost = fixture["costCredits"]
                can_buy = trust >= fixture["unlockTrust"] and credits >= purchase_cost
                if can_buy:
                    credits -= purchase_cost
                    purchased = True
            rows.append({
                "waveId": wave["id"],
                "people": people,
                "boardedAtClearFloor": boarded,
                "earnedCredits": earned,
                "trust": trust,
                "plannedPurchase": purchase_id or "",
                "purchaseCost": purchase_cost,
                "purchaseCompleted": purchased,
                "endingCredits": credits,
            })
    return rows


def render_report(
    content: dict[str, Any],
    economy: dict[str, Any],
    scenarios: list[dict[str, Any]],
    early_route: list[dict[str, Any]],
    transaction_checks: dict[str, Any],
    small_grant_check: dict[str, int | bool],
) -> str:
    """Render deterministic budget-envelope results with explicit evidence limits."""
    campaign = economy["campaign"]
    wave_count = sum(len(terminal["waves"]) for terminal in content["terminals"])
    base = next(row for row in scenarios if row["boardingPercentAssumption"] == 60)
    first_end = next(row for row in early_route if row["waveId"] == "TINBELL_01")
    third_end = next(row for row in early_route if row["waveId"] == "TINBELL_03")
    lines = [
        "# Campaign Economy Budget Envelope",
        "",
        "**Evidence class:** deterministic ledger arithmetic from authored passenger counts and explicit assumed boarding percentages. This is not a route/queue simulation, balance proof, player result, or fun test.",
        "",
        f"- Campaign input: {len(content['terminals'])} terminals, {wave_count} operations, {base['totalPeople']} authored individual travelers.",
        "- Scenario labels are analyst-set campaign-wide boarding assumptions, not measured player cohorts.",
        f"- Reward model: {economy['campaign']['creditsPerOnTimePerson']} CR per newly paid on-time person, {economy['campaign']['firstClearCredits']} CR per first clear, {economy['campaign']['firstClearTrust']} TR per first clear, and {economy['campaign']['masteryTrustBonus']} TR once per wave at {economy['campaign']['masteryThresholdPercent']}%.",
        "- Concession sales, stock purchases, retry recovery, upgrade spending, and fixture salvage are excluded from the comparison table below.",
        "",
        "## One-attempt campaign envelopes",
        "",
        "| Labeled ledger scenario | Assumed on-time rate | Waves reached | Boarded people | First clears | Fare CR | Clear-bonus CR | Ending CR before optional purchases/stock | Trust |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for result in scenarios:
        lines.append(
            f"| {result['scenario']} | {result['boardingPercentAssumption']}% | {len(result['waveRows'])} | {result['boardedPeople']} | {result['firstClears']} | {result['fareCredits']} | {result['firstClearCredits']} | {result['endingCreditsBeforePurchasesAndStock']} | {result['endingTrust']} |"
        )

    stalled = next(row for row in scenarios if row["boardingPercentAssumption"] == 50)
    lines.extend([
        "",
        f"At 50%, the sequence stops at the first uncleared operation ({stalled['progressionStoppedAt']}); small waves can still pass because whole-person rounding may lift their actual rate above 60%. This is one attempt only, with no retry or player-improvement model.",
        "",
        "## Trust gate reachability",
        "",
        "With one first-clear Trust per authored operation, thresholds 3, 6, 8, 12, 14, 18, and 22 are reached after the same-numbered successful clear. Parcel Locker is available at 12 TR, after the first 12 campaign clears and before GULL_01 (campaign wave 13), where the parcel lesson begins. The 40-Trust Regional Signal Network additionally requires LANTERN_06_CLEARED, so it remains an optional endgame capability. The 60-Trust cap is reached only if every operation is cleared and every operation also earns its one-time 95% Trust bonus.",
        "",
        "## Early optional-purchase affordability",
        "",
        "The following ledger assumes minimum whole-person counts for a 60% clear, no stock orders, and the purchases listed. It checks cash and Trust only; it does not claim either fixture improves the route or causes the assumed result.",
        "",
        "| Checkpoint | Cash before purchase | Planned purchase | Cost | Cash after | Affordable |",
        "|---|---:|---|---:|---:|---|",
        f"| After TINBELL_01 | {first_end['endingCredits'] + first_end['purchaseCost']} | Queue Rails | {first_end['purchaseCost']} | {first_end['endingCredits']} | {first_end['purchaseCompleted']} |",
        f"| After TINBELL_03 | {third_end['endingCredits'] + third_end['purchaseCost']} | Ticket Kiosk | {third_end['purchaseCost']} | {third_end['endingCredits']} | {third_end['purchaseCompleted']} |",
        "",
        "## Small Grant setup reserve",
        "",
        f"- Starting Credits are {small_grant_check['startingCredits']}; the permitted {small_grant_check['purchaseFixtureName']} purchase costs {small_grant_check['purchaseCost']} CR and leaves {small_grant_check['creditsAfterPurchase']} CR. The authored minimum after setup is {small_grant_check['minimumCreditsRemaining']} CR, so the purchase is allowed, affordable, and meets the reserve (`{small_grant_check['reserveMetAfterPurchase']}`).",
        f"- The challenge's {small_grant_check['onTimePeoplePercent']}% on-time requirement and actual shift outcome are not tested by this arithmetic check.",
        "",
        "## Transaction and resource-bound checks",
        "",
        "These are ledger checks against the declared transaction rules, not runtime exploits or game implementation tests.",
        "",
        f"- **Worked failed attempt:** buy two snacks for {transaction_checks['snackOrderCost']} CR; five previously unpaid boarders add {transaction_checks['firstTimeFareCredits']} CR and two unique snack requests add {transaction_checks['firstAttemptSaleCredits']} CR, ending at {transaction_checks['workedFirstAttemptCredits']} CR. The attempt does not clear (5/10).",
        f"- **Retry idempotency assumption:** replaying those same person/request IDs adds no fare or sale and consumes no second crate; cash stays {transaction_checks['sameIdRetryCredits']} CR. One new boarder adds 2 CR, and reaching 6/10 then awards 12 CR and 1 TR, ending at {transaction_checks['sixOfTenRetryCreditsAfterClear']} CR. Configured sale/stock claim-scope check = `{transaction_checks['sameIdRetryNoAdditionalSaleOrStockUse']}`; runtime persistence is not implemented or validated here.",
        f"- **Stock caps:** start with {transaction_checks['startingStockCrates']} crates. Buying {transaction_checks['additionalSnackCratesToCap']} snack crates costs {transaction_checks['costToReachCapWithSnacks']} CR, leaves {transaction_checks['creditsAfterCapPurchase']} CR, and fills the {transaction_checks['maximumOwnedInventoryCrates']}-crate total-owned cap; further purchases are blocked. The warehouse's separate location cap is {transaction_checks['warehouseCapacityCrates']} crates. Allocating any of this stock to terminal stores does not change the global total; each terminal's stock and par levels remain inside the same cap.",
        f"- **No debt / offline / replay:** debt allowed = `{transaction_checks['debtAllowed']}`; at 0 CR, a {transaction_checks['snackWholesaleCost']}-CR snack order is rejected by the no-debt rule (`{transaction_checks['zeroBalanceSnackOrderRejectedByNoDebtRule']}`). Offline progress enabled = `{transaction_checks['offlineProgressEnabled']}` ({economy['offlineProgress']['creditsPerOfflineSecond']} CR and {economy['offlineProgress']['trustPerOfflineSecond']} TR per offline second); cleared-wave replay policy = `{transaction_checks['replayRewardPolicy']}`. These data settings prevent configured rewards from those sources; they are not runtime enforcement checks.",
        f"- **Trust reward cap:** configured maximum is {transaction_checks['maximumTrust']} TR; maximum calculation is {transaction_checks['computedMaximumTrust']} TR ({campaign['firstClearTrust']} per first clear × {campaign['authoredWaveCount']} plus {campaign['masteryTrustBonus']} per mastery result × {campaign['authoredWaveCount']}). Mastery bonus once-per-wave setting = `{transaction_checks['masteryBonusOncePerWave']}`; claim scope = `{campaign['masteryTrustClaimScope']}`.",
        "",
        "## Stock margin facts",
        "",
        "| Good | Wholesale | Sale | Net if sold |",
        "|---|---:|---:|---:|",
    ])
    for good in economy["goods"]:
        lines.append(
            f"| {good['name']} | {good['wholesaleCostCredits']} CR | {good['salePriceCredits']} CR | {good['salePriceCredits'] - good['wholesaleCostCredits']} CR |"
        )
    lines.extend([
        "",
        "Net margin is a fact of the listed item prices; total campaign concession demand and optimal stock choices have not been simulated here.",
        "",
        "## Limits and next technical validation",
        "",
        "This budget harness assumes a boarding percentage per wave rather than deriving boarding from paths, queues, services, gates, layouts, player commands, or automation. It cannot establish that the percentage is achievable. It does establish fare/clear arithmetic under the stated assumptions, Trust-gate timing for a sequence of first clears, early purchase affordability, and example transaction arithmetic. It does not validate route feasibility, overall balance, fun, player performance, or runtime anti-exploit enforcement.",
        "",
        "Before implementation, add the deterministic shift simulator described in [Simulation and Validation](../../12_Simulation_and_Validation/SIMULATION_AND_AUTOMATION.md), then replace these percentage inputs with event outcomes from actual passenger paths and service queues. Human play and commercial tests remain separate evidence gates.",
        "",
    ])
    return "\n".join(lines)


def main() -> None:
    """Calculate and save the campaign budget envelope from current owner data."""
    content = load_json(CONTENT_PATH)
    economy = load_json(ECONOMY_PATH)
    party_sizes = {profile["id"]: profile["partySize"] for profile in content["passengerTypes"]}
    scenarios = [
        {
            **simulate_single_attempt_envelope(content["terminals"], party_sizes, economy, percent),
            "scenario": label,
        }
        for label, percent in BOARDING_SCENARIOS
    ]
    early_route = simulate_early_upgrade_route(content["terminals"], party_sizes, economy)
    transaction_checks = simulate_transaction_checks(economy)
    small_grant_check = simulate_small_grant_budget_check(content, economy)
    REPORT_PATH.write_text(
        render_report(content, economy, scenarios, early_route, transaction_checks, small_grant_check),
        encoding="utf-8",
    )
    for scenario in scenarios:
        print(
            f"{scenario['scenario']:<12} {scenario['boardingPercentAssumption']:>3}%: "
            f"boarded={scenario['boardedPeople']}, clears={scenario['firstClears']}, "
            f"CR={scenario['endingCreditsBeforePurchasesAndStock']}, TR={scenario['endingTrust']}"
        )
    print(f"Early purchases: TINBELL_01={early_route[0]['purchaseCompleted']}; "
          f"TINBELL_03={early_route[2]['purchaseCompleted']}; report={REPORT_PATH}")
    print(
        f"Small Grant setup ({small_grant_check['purchaseFixtureName']}): {small_grant_check['startingCredits']} CR - "
        f"{small_grant_check['purchaseCost']} CR = "
        f"{small_grant_check['creditsAfterPurchase']} CR; "
        f"reserve met={small_grant_check['reserveMetAfterPurchase']}"
    )


if __name__ == "__main__":
    main()
