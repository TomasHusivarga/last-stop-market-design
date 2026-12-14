"""Run deterministic network-cycle reference scenarios on the campaign route engine."""

from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys
from typing import Any

PHYSICAL_PATH = Path(__file__).with_name("no_purchase_campaign_simulator.py")
PHYSICAL_SPEC = importlib.util.spec_from_file_location("no_purchase_campaign_simulator", PHYSICAL_PATH)
physical = importlib.util.module_from_spec(PHYSICAL_SPEC)
sys.modules[PHYSICAL_SPEC.name] = physical
PHYSICAL_SPEC.loader.exec_module(physical)


GAME_SHEET_ROOT = Path(__file__).resolve().parents[2]
CONTENT_PATH = GAME_SHEET_ROOT / "06_Progression_and_Content" / "content_database.json"
ECONOMY_PATH = GAME_SHEET_ROOT / "05_Economy_and_Balancing" / "data" / "economy.json"
REPORT_PATH = GAME_SHEET_ROOT / "outputs" / "simulations" / "incremental_network_results.md"
CHECKPOINT_ADAPTER_PATH = Path(__file__).with_name("incremental_campaign_checkpoint_adapter.py")
CONTRACT_PATH = GAME_SHEET_ROOT / "15_Decision_Records" / "INCREMENTAL_REDESIGN_CONTRACT.md"
STRATEGIES = (
    "minimal", "infrastructure", "commerce", "automation", "balanced",
    "poor-but-recoverable", "optimized",
)
STRATEGY_FIXTURE_POLICY = {
    "infrastructure": ("queue-rails", "ticket-kiosk", "covered-walkway"),
    "commerce": ("stock-runner",),
    "automation": ("stock-runner", "dispatch-board", "second-boarding-gate"),
    "balanced": ("dispatch-board", "second-boarding-gate"),
    "optimized": ("dispatch-board", "second-boarding-gate"),
}
STRATEGY_GATE_ASSIGNMENT_POLICY = {
    "automation": "balanced_gate_load",
    "balanced": "balanced_gate_load",
    "optimized": "balanced_gate_load",
}
GATE_ASSIGNMENT_FIXTURE_IDS = ("dispatch-board", "second-boarding-gate")
STAGES = ("early", "mid", "late")
STAGE_CYCLES = {"early": 1, "mid": 3, "late": 5}
STRESS_CYCLE_COUNT = 20
CAMPAIGN_SEED = 173
CONTRACT_SEQUENCE = ("regional-connection", "market-transfer", "weather-rush", "regional-connection", "market-transfer")
STRATEGY_NODE_ORDER = {
    "minimal": (),
    "infrastructure": ("flow-service-tempo", "flow-queue-resilience", "flow-gate-throughput", "flow-coastal-cover", "east-wing-expansion", "second-east-wing-expansion"),
    "commerce": ("commerce-concession-throughput", "commerce-stock-par", "commerce-warehouse-capacity", "commerce-market-lane-capacity", "commerce-bulk-ordering", "commerce-parcel-pickup"),
    "automation": ("automation-remote-throughput", "automation-gate-assignment", "automation-policy-preset", "automation-stock-transfer", "automation-dispatch-capacity", "automation-bottleneck-report"),
    "balanced": ("automation-gate-assignment", "flow-service-tempo", "commerce-concession-throughput", "automation-remote-throughput", "network-reputation-hold", "flow-queue-resilience", "commerce-stock-par", "east-wing-expansion"),
    "poor-but-recoverable": ("network-reputation-hold", "commerce-concession-throughput", "flow-service-tempo", "automation-remote-throughput", "network-demand-forecast"),
    "optimized": ("automation-gate-assignment", "flow-service-tempo", "flow-queue-resilience", "commerce-concession-throughput", "automation-remote-throughput", "commerce-stock-par", "flow-gate-throughput", "east-wing-expansion", "second-east-wing-expansion"),
}
LIMITATIONS = [
    "Design reference only: this is not Unity runtime, playtest, or player-behavior evidence.",
    "Network demand uses authored contract party mixes with seeded arrival times and optional request draws; dynamic Free Play party-mix selection is not used because these contracts author fixed mixes.",
    "Optional requests use the physical engine's service routing, queue waits, placed fixtures, and availableStock; completed sales settle even if boarding later fails.",
    "Network-generated waves schedule Gate A by default. In this matrix, Automation, Balanced, and Optimized use saved balanced_gate_load in two late cycles each and assign four parties to Gate B; early and mid rows do not activate the policy. Matched outcomes show no on-time boarding gain. This is policy activation and routing evidence only, not throughput, financial, or player-value evidence.",
    "A reduction in total gate-arrival ticks is an operational screening measure only; it is not directly valued in Credits and does not establish financial payback.",
    "Automation is represented as saved remote throughput effects, optional per-terminal gate policies, and active/standby operation; manual command timing and other automated dispatch choices are not modeled.",
    "Early, mid, and late checkpoints are synthetic design states built from fresh authored-campaign settlements through TINBELL_06, GULL_06, and LANTERN_06; they are not live saves. Upgrade, reputation, policy, and terminal stock assumptions are explicit in checkpoint provenance.",
    "Fixture purchase policies cover Queue Rails, Self-Service Ticket Kiosk, Covered Walkway, and Stock Runner, plus the paired Dispatch Board/Second Boarding Gate capability for profiles that research gate assignment. The pair is attempted only on authored dual-gate layouts after its policy and budget are available, and only when a matched policy-only physical comparison improves without reducing on-time people; other fixture purchases remain unmodeled.",
    "Queue/service times are rounded upward to the next 0.25-second simulation tick after percentage reductions, with a one-tick minimum.",
    "D-045 weather: weather-rush uses two ticks per exposed cell under coastal-squall; Coastal Cover removes one tick on every exposed cell and Covered Walkway removes one additional tick only under its covered footprint, clamped to zero by the physical engine.",
]


def load_json(path: Path) -> dict[str, Any]:
    """Load an authoritative UTF-8 JSON object."""
    with path.open("r", encoding="utf-8") as source:
        value = json.load(source)
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    return value


def sha256_file(path: Path) -> str:
    """Hash the exact input bytes for report provenance."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_data_contract(economy: dict[str, Any], content: dict[str, Any]) -> None:
    """Reject inputs that do not satisfy the current network contract and D-043 Charter rules."""
    missing: list[str] = []
    nodes = economy.get("researchNodes")
    synergies = economy.get("synergies")
    network = economy.get("networkOperations")
    if not isinstance(nodes, list):
        missing.append("economy.researchNodes[]")
    if not isinstance(synergies, list):
        missing.append("economy.synergies[]")
    if not isinstance(network, dict):
        missing.append("economy.networkOperations")
    else:
        reputation = network.get("routeReputation")
        if not isinstance(reputation, dict):
            missing.append("economy.networkOperations.routeReputation")
        else:
            for name in ("maximumLevel", "qualifyingCycles", "qualificationOnTimePercent", "peoplePerLevel", "maximumContractPeople"):
                if name not in reputation:
                    missing.append(f"economy.networkOperations.routeReputation.{name}")
        if network.get("cycleDurationSeconds") != 180 or network.get("departureTimesSeconds") != [90, 180]:
            missing.append("economy.networkOperations 180-second/two-departure clock")
        if not isinstance(network.get("settlement"), dict) or not isinstance(network.get("seedRules"), dict):
            missing.append("economy.networkOperations settlement and seedRules")
        if type(network.get("stockRunnerBaseCratesPerTerminalCycle")) is not int or network["stockRunnerBaseCratesPerTerminalCycle"] != 4:
            missing.append("economy.networkOperations.stockRunnerBaseCratesPerTerminalCycle=4")
        if network.get("stockRunnerTransferRequiresPositivePar") is not True:
            missing.append("economy.networkOperations.stockRunnerTransferRequiresPositivePar=true")
    stock_runner_id = network.get("stockRunnerTransferFixtureId", "stock-runner") if isinstance(network, dict) else "stock-runner"
    stock_runner = next((fixture for fixture in economy.get("fixtures", []) if fixture.get("id") == stock_runner_id), None)
    if stock_runner is None or stock_runner.get("effectId") != "transfer_shared_stock_to_par":
        missing.append("economy.fixtures stockRunnerTransferFixtureId with transfer_shared_stock_to_par effect")
    templates = content.get("networkContracts")
    if not isinstance(templates, list):
        missing.append("content.networkContracts[]")
    else:
        ids = {item.get("id") for item in templates if isinstance(item, dict)}
        for contract_id in CONTRACT_SEQUENCE[:3]:
            if contract_id not in ids:
                missing.append(f"content.networkContracts[]/{contract_id}")
        weather_rush = next((item for item in templates if item.get("id") == "weather-rush"), None)
        if weather_rush and weather_rush.get("weatherProfileId") != "coastal-squall":
            missing.append("content.networkContracts/weather-rush.weatherProfileId=coastal-squall")
        if any(item.get("id") != "weather-rush" and item.get("weatherProfileId") == "coastal-squall" for item in templates):
            missing.append("content.networkContracts/coastal-squall-is-weather-rush-only")
    weather_profiles = {item.get("id"): item for item in content.get("weatherProfiles", []) if isinstance(item, dict)}
    if weather_profiles.get("coastal-rain", {}).get("extraWalkTicksPerExposedCell") != 1:
        missing.append("content.weatherProfiles/coastal-rain.extraWalkTicksPerExposedCell=1")
    if weather_profiles.get("coastal-squall", {}).get("extraWalkTicksPerExposedCell") != 2:
        missing.append("content.weatherProfiles/coastal-squall.extraWalkTicksPerExposedCell=2")
    if not isinstance(content.get("networkContractLayouts"), list) or len(content["networkContractLayouts"]) != 5:
        missing.append("content.networkContractLayouts[5]")
    if not isinstance(content.get("terminalExpansionStages"), list) or len(content["terminalExpansionStages"]) != 5:
        missing.append("content.terminalExpansionStages[5]")
    if not isinstance(content.get("freePlay", {}).get("generation"), dict):
        missing.append("content.freePlay.generation")
    if missing:
        raise ValueError("Incremental redesign data contract is incomplete:\n- " + "\n- ".join(missing))
    if len(nodes) != 24 or len({node.get("id") for node in nodes}) != 24:
        raise ValueError("economy.researchNodes[] must contain 24 distinct definitions")
    if len(synergies) != 4:
        raise ValueError("economy.synergies[] must contain four definitions")
    if sum(node.get("maximumLevel", 0) for node in nodes) != 36:
        raise ValueError("economy.researchNodes[] must define 36 unique purchasable levels")


def settle_once(claims: set[str], claim_id: str, amount: int, balance: int, maximum: int) -> tuple[int, bool]:
    """Apply one bounded transaction at most once and return the new balance."""
    if claim_id in claims or (amount < 0 and balance + amount < 0):
        return balance, False
    claims.add(claim_id)
    return min(maximum, balance + amount), True


def recoverable_reputation(current: int, on_time_percent: int, cycles_at_level: int, economy: dict[str, Any]) -> tuple[int, int]:
    """Apply route reputation progress; a nonqualifying cycle pauses the streak."""
    rule = economy["networkOperations"]["routeReputation"]
    if on_time_percent >= rule["qualificationOnTimePercent"]:
        cycles_at_level += 1
        if cycles_at_level >= rule["qualifyingCycles"]:
            return min(rule["maximumLevel"], current + 1), 0
    return current, cycles_at_level


class XorShift32:
    """Implement the content database's deterministic 32-bit generator."""

    def __init__(self, seed: int, generation: dict[str, Any]):
        """Initialize a generator with the authored zero-seed substitute."""
        self.state = seed or generation["prng"]["zeroSeedSubstitute"]

    def next(self) -> int:
        """Return the next unsigned 32-bit state."""
        self.state ^= (self.state << 13) & 0xFFFFFFFF
        self.state ^= self.state >> 17
        self.state ^= (self.state << 5) & 0xFFFFFFFF
        self.state &= 0xFFFFFFFF
        return self.state

    def bounded(self, bound: int) -> int:
        """Use unbiased rejection sampling for an integer in [0, bound)."""
        if bound <= 0 or bound > 2**32:
            raise ValueError("Generator bound must be in [1, 2^32]")
        threshold = (2**32) % bound
        value = self.next()
        while value < threshold:
            value = self.next()
        return value % bound


def _cycle_seed(campaign_seed: int, sequence: int) -> int:
    """Use the save-contract digest of campaign seed and global cycle sequence."""
    if not 0 <= campaign_seed <= 0xFFFFFFFF or not 1 <= sequence <= 0xFFFFFFFFFFFFFFFF:
        raise ValueError("Network seed inputs are outside their authored unsigned ranges")
    encoded = b"LSM-NETWORK-CYCLE-V1" + campaign_seed.to_bytes(4, "little") + sequence.to_bytes(8, "little")
    return int.from_bytes(hashlib.sha256(encoded).digest()[:4], "little")


def checkpoint_from_save_payload(payload: dict[str, Any], economy: dict[str, Any]) -> dict[str, Any]:
    """Adapt a validated version-3 save payload to immutable network-start state."""
    required = ("campaignSeed", "nextNetworkCycleSequence", "wallet", "warehouse", "terminals")
    missing = [key for key in required if key not in payload]
    if missing:
        raise ValueError("Save payload lacks network checkpoint fields: " + ", ".join(missing))
    terminal_records = payload["terminals"]
    if not isinstance(terminal_records, list) or len(terminal_records) != 5:
        raise ValueError("Save payload must contain the five authored terminal records")
    if sum(terminal.get("networkMode") == "active" and terminal.get("commissioned") is True for terminal in terminal_records) > 1:
        raise ValueError("Save payload may have at most one commissioned Active focus terminal")
    all_commissioned = [terminal for terminal in terminal_records if terminal.get("commissioned") is True]
    completed_shift_ids = list(payload.get("completedShiftIds", []))
    campaign_milestones = set(payload.get("unlockedIds", []))
    campaign_milestones.update(f"{shift_id}_CLEARED" for shift_id in completed_shift_ids if isinstance(shift_id, str))
    standby_terminal_ids = [terminal["terminalId"] for terminal in all_commissioned if terminal.get("networkMode") == "standby"]
    commissioned = [
        terminal for terminal in terminal_records
        if terminal.get("commissioned") is True and terminal.get("networkMode") in {"active", "automated"}
    ]
    warehouse = {entry["itemId"]: entry["quantity"] for entry in payload["warehouse"]}
    warehouse_crates = sum(warehouse.values())
    terminal_crates = sum(entry["quantity"] for terminal in terminal_records for entry in terminal.get("inventory", []))
    if warehouse_crates > economy["limits"]["warehouseCapacityCrates"]:
        raise ValueError("Save warehouse exceeds its location capacity")
    if warehouse_crates + terminal_crates > economy["limits"]["maximumOwnedInventoryCrates"]:
        raise ValueError("Save inventory exceeds the total owned-stock cap")
    return {
        "campaignSeed": payload["campaignSeed"],
        "cycleSequence": payload["nextNetworkCycleSequence"],
        "openNetworkCycle": copy.deepcopy(payload.get("openNetworkCycle")),
        "activeCoastalCharter": copy.deepcopy(payload.get("activeCoastalCharter")),
        "committedMutationSequence": payload.get("committedMutationSequence", 0),
        "claims": [claim["claimId"] for claim in payload.get("claims", [])],
        "transactionIds": list(payload.get("transactionIds", [])),
        "credits": payload["wallet"]["credits"],
        "trust": payload["wallet"]["trust"],
        "warehouse": warehouse,
        "unlocks": list(payload.get("unlockedIds", [])),
        "completedShiftIds": completed_shift_ids,
        "campaignMilestones": sorted(campaign_milestones),
        "commissionedTerminals": [
            {
                "terminalId": terminal["terminalId"],
                "mode": terminal["networkMode"],
                "reputation": terminal["routeReputation"],
                "reputationProgressCycles": terminal["reputationProgressCycles"],
                "layoutId": terminal["layoutId"],
                "fixtures": copy.deepcopy(terminal["fixtures"]),
                "upgradeLevels": dict(terminal["upgradeLevels"]),
                "automationPolicies": dict(terminal["automationPolicies"]),
                "parLevels": copy.deepcopy(terminal["parLevels"]),
                "inventory": {entry["itemId"]: entry["quantity"] for entry in terminal["inventory"]},
                "expansionIds": list(terminal["expansionIds"]),
            }
            for terminal in commissioned
        ],
        "commissionedTerminalCount": len(all_commissioned),
        "standbyTerminalIds": standby_terminal_ids,
        "uncommissionedTerminalIds": [terminal["terminalId"] for terminal in terminal_records if terminal.get("commissioned") is not True],
        "uncommissionedTerminalCount": 5 - len(all_commissioned),
        "totalOwnedInventoryCap": economy["limits"]["maximumOwnedInventoryCrates"],
        "warehouseCapacityCap": economy["limits"]["warehouseCapacityCrates"],
    }


def stock_capacity_remaining(inventory: dict[str, int], limits: dict[str, Any], total_owned_crates: int | None = None, effects: dict[str, int] | None = None) -> dict[str, int]:
    """Return the binding room under separate location and total ownership limits."""
    owned = sum(inventory.values()) if total_owned_crates is None else total_owned_crates
    effects = effects or {}
    return {
        "warehouse": max(0, min(limits["warehouseCapacityCrates"] + effects.get("warehouseCapacityCratesAdd", 0), limits["absoluteWarehouseCapacityCrates"]) - sum(inventory.values())),
        "owned": max(0, min(limits["maximumOwnedInventoryCrates"] + effects.get("maximumOwnedInventoryCratesAdd", 0), limits["absoluteMaximumOwnedInventoryCrates"]) - owned),
    }


def matched_payback(purchase_cost: int, with_margin: int, without_margin: int) -> dict[str, Any]:
    """Compute direct payback only from a positive matched marginal operating gain."""
    marginal = with_margin - without_margin
    if marginal <= 0:
        return {"marginalOperatingCreditsPerCycle": marginal, "paybackCycles": None, "status": "no_direct_payback"}
    return {"marginalOperatingCreditsPerCycle": marginal, "paybackCycles": purchase_cost / marginal, "status": "modeled"}


def network_claim_id(cycle_sequence: int, terminal_id: str, event_id: str, claim_kind: str) -> str:
    """Derive the save-contract's stable network event claim identifier."""
    if any("\n" in value for value in (terminal_id, event_id, claim_kind)):
        raise ValueError("Network claim identity fields cannot contain line breaks")
    canonical = f"LSM-NETWORK-CLAIM-V1\ncycle-{cycle_sequence}\n{terminal_id}\n{event_id}\n{claim_kind}"
    return "nclaim-" + hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:57]


def network_transaction_id(cycle_sequence: int, terminal_id: str, event_id: str, transaction_kind: str) -> str:
    """Derive a save-safe stable ID for an exact-once network purchase transaction."""
    if any("\n" in value for value in (terminal_id, event_id, transaction_kind)):
        raise ValueError("Network transaction identity fields cannot contain line breaks")
    canonical = f"LSM-NETWORK-TRANSACTION-V1\ncycle-{cycle_sequence}\n{terminal_id}\n{event_id}\n{transaction_kind}"
    return "ntransaction-" + hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:51]


def generate_cycle_wave(
    contract: dict[str, Any], terminal_id: str, sequence: int, reputation: int,
    content: dict[str, Any], economy: dict[str, Any], campaign_seed: int = CAMPAIGN_SEED,
    seed_override: int | None = None,
    party_mix_override: list[dict[str, Any]] | None = None,
) -> tuple[dict[str, Any], int]:
    """Expand an authored contract mix into seeded parties and departure assignments."""
    generation = content["freePlay"]["generation"]
    seed = seed_override if seed_override is not None else _cycle_seed(campaign_seed, sequence)
    rng = XorShift32(seed, generation)
    profile_by_id = {profile["id"]: profile for profile in content["passengerTypes"]}
    groups = [dict(group) for group in (party_mix_override if party_mix_override is not None else contract["partyMix"])]
    if party_mix_override is None:
        reputation_people = min(
            reputation * economy["networkOperations"]["routeReputation"]["peoplePerLevel"],
            economy["networkOperations"]["routeReputation"]["maximumContractPeople"] - contract["baseDemandPeople"],
        )
        commuter_mix = next((entry for entry in groups if entry["passengerProfileId"] == contract["reputationDemandProfileId"]), None)
        if reputation_people > 0:
            if commuter_mix is None:
                groups.append({"passengerProfileId": contract["reputationDemandProfileId"], "partyCount": reputation_people})
            else:
                commuter_mix["partyCount"] += reputation_people
    requested_count = sum(group["partyCount"] for group in groups)
    wave_id = f"NET_{sequence:03d}_{terminal_id}"
    parties = []
    for group_index, group in enumerate(groups):
        profile_id = group["passengerProfileId"]
        profile = profile_by_id[profile_id]
        for party_index in range(group["partyCount"]):
            generation_ordinal = f"g{group_index:02d}:p{party_index:02d}"
            parties.append({"generationOrdinal": generation_ordinal, "profileId": profile_id, "profile": profile})
    parties.sort(key=lambda party: party["generationOrdinal"])
    for physical_group_index, party in enumerate(parties):
        party["partyId"] = f"{wave_id}:g{physical_group_index:02d}:p00"
    departure_times = contract["departureTimesSeconds"]
    min_before = generation["minimumArrivalSecondsBeforeDeparture"]
    max_before = generation["maximumArrivalSecondsBeforeDeparture"]
    parties_by_departure = [0 for _ in departure_times]
    arrival_groups = []
    optional_requests = {}
    chance_numerator = generation["optionalRequestChanceNumerator"]
    chance_denominator = generation["optionalRequestChanceDenominator"]
    for index, party in enumerate(parties):
        departure_count = len(departure_times)
        departure_index = index if index < departure_count else rng.bounded(departure_count)
        parties_by_departure[departure_index] += 1
        latest = departure_times[departure_index] - min_before
        earliest = departure_times[departure_index] - max_before
        at_seconds = earliest + rng.bounded(latest - earliest + 1)
        party["arrivalSeconds"] = at_seconds
        party["departureIndex"] = departure_index
        party["originId"] = "dock-entry"
        if rng.bounded(chance_denominator) < chance_numerator:
            eligible = sorted(set(party["profile"].get("optionalServices", [])) & set(contract["optionalRequestServiceIds"]))
            if eligible:
                service_id = eligible[rng.bounded(len(eligible))]
                request = {"serviceId": service_id}
                if service_id == "tea-or-snack":
                    request["goodId"] = ("tea", "snack")[rng.bounded(2)]
                elif service_id == "snack":
                    request["goodId"] = "snack"
                elif service_id == "parcel":
                    request["goodId"] = "parcel"
                optional_requests[party["partyId"]] = request
        arrival_groups.append({
            "atSeconds": at_seconds,
            "profileId": party["profileId"],
            "count": 1,
            "originId": "dock-entry",
            "departureIndex": departure_index,
        })
    total_people = sum(party["profile"]["partySize"] for party in parties)
    if total_people > economy["networkOperations"]["routeReputation"]["maximumContractPeople"]:
        raise ValueError(f"Generated {total_people} people, over the authored contract cap")
    wave = {
        "id": wave_id,
        "durationSeconds": contract["durationSeconds"],
        "partyCount": requested_count,
        "arrivalGroups": arrival_groups,
        "clearThresholdPercent": economy["campaign"]["clearThresholdPercent"],
        "departureCount": len(departure_times),
        "departureTimesSeconds": list(departure_times),
        "departureGateIds": ["gate-a" for _ in departure_times],
        "weatherProfileId": contract["weatherProfileId"],
    }
    wave["optionalRequests"] = optional_requests
    wave["generatedPeople"] = total_people
    wave["generatedPartiesByDeparture"] = parties_by_departure
    wave["partyMix"] = groups
    return wave, seed


def _terminal_records(content: dict[str, Any]) -> list[dict[str, Any]]:
    """Join five network layout profiles to authored campaign terminals."""
    terminals = {terminal["id"]: terminal for terminal in content["terminals"]}
    return [
        {**mapping, "terminal": terminals[mapping["terminalId"]]}
        for mapping in content["networkContractLayouts"]
    ]


def _layout_for_cycle(content: dict[str, Any], mapping: dict[str, Any], expansion_level: int) -> str:
    """Resolve an installed expansion level to its authored layout ID."""
    stage_record = next(item for item in content["terminalExpansionStages"] if item["terminalId"] == mapping["terminalId"])
    return stage_record["stages"][min(expansion_level, len(stage_record["stages"])) - 1]["layoutId"] if expansion_level else stage_record["baseLayoutId"]


def _effect_values(economy: dict[str, Any], node_levels: dict[tuple[str, str], int], terminal_id: str, automated: bool) -> dict[str, Any]:
    """Resolve node and synergy additions, then clamp metrics at their authored caps."""
    nodes = {node["id"]: node for node in economy["researchNodes"]}
    totals: dict[str, Any] = {}
    levels: dict[str, int] = {}
    for (node_id, scope_id), level in node_levels.items():
        if scope_id not in {"global", terminal_id}:
            continue
        node = nodes[node_id]
        levels[node_id] = max(levels.get(node_id, 0), level)
        for level_record in node.get("levelEffects", []):
            if level_record["level"] > level:
                continue
            for effect in level_record["effects"]:
                metric = effect.get("metricId")
                if metric and effect.get("operation") == "add":
                    applies_to = effect.get("appliesTo")
                    if metric == "marketLaneQueueSlotsAdd" and applies_to != "when_second_market_lane_is_installed":
                        raise ValueError(f"Unsupported market-lane appliesTo scope {applies_to!r} in {node_id}")
                    if metric == "serviceTimeReductionBasisPoints" and applies_to not in {
                        "all_service_fixtures", "queue_rail_adjacent_service",
                        "tea_snack_and_parcel_services", "parcel_locker",
                        "when_second_market_lane_is_installed",
                    }:
                        raise ValueError(f"Unsupported service-time appliesTo scope {applies_to!r} in {node_id}")
                    if (
                        metric == "stockRunnerCratesPerCycleAdd"
                        and effect.get("appliesTo") in {
                            "automated_network_cycle_with_stock_runner_fixture_and_positive_par",
                            "all_automated_network_cycles_with_stock_runner_fixture_and_positive_par",
                        }
                        and not automated
                    ):
                        continue
                    if automated and effect.get("appliesTo") == "focus_terminals_only":
                        continue
                    if metric == "serviceTimeReductionBasisPoints" and applies_to != "all_service_fixtures":
                        scoped = totals.setdefault("serviceTimeReductionByScope", {})
                        scoped[applies_to] = scoped.get(applies_to, 0) + effect["value"]
                    elif metric == "marketLaneQueueSlotsAdd":
                        scoped = totals.setdefault("marketLaneQueueSlotsByScope", {})
                        scoped[effect.get("appliesTo")] = scoped.get(effect.get("appliesTo"), 0) + effect["value"]
                    else:
                        totals[metric] = totals.get(metric, 0) + effect["value"]
    for synergy in economy["synergies"]:
        if all(levels.get(requirement["nodeId"], 0) >= requirement["minimumLevel"] for requirement in synergy["requires"]):
            effect = synergy["effect"]
            metric = effect.get("metricId")
            if metric and effect.get("operation") == "add":
                totals[metric] = totals.get(metric, 0) + effect["value"]
    cap_by_metric = {item["metricId"]: item["maximumValue"] for item in economy["upgradeProgression"]["metricCaps"]}
    for metric, maximum in cap_by_metric.items():
        if metric in totals:
            totals[metric] = min(totals[metric], maximum)
    if automated:
        totals["serviceTimeReductionBasisPoints"] = min(
            cap_by_metric.get("serviceTimeReductionBasisPoints", 2500),
            totals.get("serviceTimeReductionBasisPoints", 0) + totals.get("remoteServiceTimeReductionBasisPoints", 0),
        )
    for scope_values in (totals.get("serviceTimeReductionByScope", {}),):
        for scope, value in scope_values.items():
            scope_values[scope] = min(cap_by_metric.get("serviceTimeReductionBasisPoints", 2500), value)
    lane_caps = {item["id"]: item["maximumValue"] for item in economy["upgradeProgression"]["metricCaps"]}
    if "when_second_market_lane_is_installed" in totals.get("marketLaneQueueSlotsByScope", {}):
        totals["marketLaneQueueSlotsByScope"]["when_second_market_lane_is_installed"] = min(
            lane_caps.get("market-lane-queue-slots", 2),
            totals["marketLaneQueueSlotsByScope"]["when_second_market_lane_is_installed"],
        )
    return totals


def _gate_assignment_counts(outcome: dict[str, Any]) -> dict[str, dict[str, int]]:
    """Count routed parties and passengers by their resolved boarding gate."""
    party_counts: dict[str, int] = {}
    people_counts: dict[str, int] = {}
    for party in outcome.get("parties", []):
        gate_id = party.get("assignedGateId")
        if gate_id is None:
            continue
        party_counts[gate_id] = party_counts.get(gate_id, 0) + 1
        people_counts[gate_id] = people_counts.get(gate_id, 0) + party.get("partySize", 0)
    return {
        "parties": dict(sorted(party_counts.items())),
        "people": dict(sorted(people_counts.items())),
    }


def _profile_priority(strategy: str) -> list[str]:
    """Return a fixed, inspectable research priority for one deterministic profile."""
    return list(STRATEGY_NODE_ORDER[strategy])


def _strategy_policies(strategy: str, saved_policies: dict[str, str] | None = None) -> dict[str, str]:
    """Apply the strategy's explicit gate policy while retaining other saved preferences."""
    policies = dict(saved_policies or {})
    policy_id = STRATEGY_GATE_ASSIGNMENT_POLICY.get(strategy)
    if policy_id is not None:
        policies["gate-assignment"] = policy_id
    return policies


def _active_terminal_records(content: dict[str, Any], commissioned_count: int, checkpoint: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    """Select stage terminals, treating the 20-cycle analysis horizon as the late network."""
    if commissioned_count not in {1, 3, 5, STRESS_CYCLE_COUNT}:
        raise ValueError("Network reference stages use 1, 3, or 5 terminals; stress uses the late five-terminal network")
    records = _terminal_records(content)[:5 if commissioned_count == STRESS_CYCLE_COUNT else commissioned_count]
    if checkpoint is None:
        return records
    commissioned_ids = {item["terminalId"] for item in checkpoint.get("commissionedTerminals", [])}
    return [record for record in records if record["terminalId"] in commissioned_ids]


def _first_positive_network_cycle(results: list[dict[str, Any]]) -> int | None:
    """Return the first sequence whose resolved participating terminals net a positive margin."""
    margins: dict[int, int] = {}
    for result in results:
        if not result.get("resolved"):
            continue
        sequence = result["sequence"]
        margins[sequence] = margins.get(sequence, 0) + result.get("operatingMargin", 0)
    return next((sequence for sequence in sorted(margins) if margins[sequence] > 0), None)


def _gate_assignment_stage_summary(
    strategy: str, results: list[dict[str, Any]], terminal_states: dict[str, dict[str, Any]],
    research_purchases: list[dict[str, Any]], fixture_purchases: list[dict[str, Any]], economy: dict[str, Any],
) -> dict[str, Any]:
    """Summarize selected policies, actual gate use, and their authored purchase costs."""
    all_party_counts: dict[str, int] = {}
    all_people_counts: dict[str, int] = {}
    policy_party_counts: dict[str, int] = {}
    policy_people_counts: dict[str, int] = {}
    policy_cycles = [result for result in results if result.get("gateAssignmentPolicyId") is not None]
    for result in results:
        counts = result.get("gateAssignmentCountsByGate", {})
        for gate_id, count in counts.get("parties", {}).items():
            all_party_counts[gate_id] = all_party_counts.get(gate_id, 0) + count
        for gate_id, count in counts.get("people", {}).items():
            all_people_counts[gate_id] = all_people_counts.get(gate_id, 0) + count
        if result.get("gateAssignmentPolicyId") is not None:
            for gate_id, count in counts.get("parties", {}).items():
                policy_party_counts[gate_id] = policy_party_counts.get(gate_id, 0) + count
            for gate_id, count in counts.get("people", {}).items():
                policy_people_counts[gate_id] = policy_people_counts.get(gate_id, 0) + count
    gate_fixture_costs = {
        fixture_id: sum(
            purchase["costCredits"] for purchase in fixture_purchases
            if purchase["fixtureId"] == fixture_id
        )
        for fixture_id in GATE_ASSIGNMENT_FIXTURE_IDS
    }
    gate_research_cost = sum(
        purchase["costCredits"] for purchase in research_purchases
        if purchase["nodeId"] == "automation-gate-assignment"
    )
    pair_comparisons = {}
    for purchase in fixture_purchases:
        comparison = purchase.get("gatePolicyBenefitComparison")
        if comparison is not None:
            key = (purchase["sequence"], purchase["terminalId"], comparison["policyId"])
            pair_comparisons.setdefault(key, comparison)
    gate_policy_id = STRATEGY_GATE_ASSIGNMENT_POLICY.get(strategy)
    return {
        "profilePolicyId": gate_policy_id,
        "policyActiveCycleCount": len(policy_cycles),
        "budgetedAssignmentsUsed": sum(result.get("automatedGateAssignmentsUsed", 0) for result in policy_cycles),
        "allResolvedPartyAssignmentsByGate": dict(sorted(all_party_counts.items())),
        "allResolvedPeopleAssignmentsByGate": dict(sorted(all_people_counts.items())),
        "policyPartyAssignmentsByGate": dict(sorted(policy_party_counts.items())),
        "policyPeopleAssignmentsByGate": dict(sorted(policy_people_counts.items())),
        "gateBInstalledTerminalIds": sorted(
            terminal_id for terminal_id, terminal in terminal_states.items()
            if any(placement["fixtureId"] == "second-boarding-gate" for placement in (terminal.get("fixtures") or []))
        ),
        "purchaseCostsCredits": {
            **gate_fixture_costs,
            "gatePolicyFixturePair": sum(gate_fixture_costs.values()),
            "automation-gate-assignment": gate_research_cost,
        },
        "pairBenefitComparisons": [
            {"sequence": key[0], "terminalId": key[1], **comparison}
            for key, comparison in sorted(pair_comparisons.items())
        ],
        "perEligibleTerminalFixtureCostsCredits": {
            fixture_id: next(fixture["costCredits"] for fixture in economy["fixtures"] if fixture["id"] == fixture_id)
            for fixture_id in GATE_ASSIGNMENT_FIXTURE_IDS
        },
    }


def _purchase_pacing_summary(
    strategy: str, checkpoint: dict[str, Any] | None, state: dict[str, Any],
    results: list[dict[str, Any]], economy: dict[str, Any], content: dict[str, Any], cycles: int,
    fixture_purchases_enabled: bool = True,
) -> list[dict[str, Any]]:
    """Report stage-start purchase gates, first purchase sequence, and interpurchase gaps."""
    policy = STRATEGY_FIXTURE_POLICY.get(strategy, ())
    if not policy:
        return []
    start_sequence = checkpoint["cycleSequence"] if checkpoint else 1
    installed = [purchase for purchase in state["fixturePurchases"]]
    attempts = [attempt for result in results for attempt in result.get("fixturePurchaseAttempts", [])]
    fixtures = {fixture["id"]: fixture for fixture in economy["fixtures"]}
    layout_by_terminal = {record["terminalId"]: record for record in _terminal_records(content)}
    checkpoint_terminals = {
        terminal["terminalId"]: terminal for terminal in (checkpoint or {}).get("commissionedTerminals", [])
    }
    gate_assignment_level_at_start = max(
        (
            terminal.get("upgradeLevels", {}).get("automation-gate-assignment", 0)
            for terminal in checkpoint_terminals.values()
        ),
        default=0,
    )
    output = []
    for fixture_id in policy:
        fixture = fixtures[fixture_id]
        reasons = []
        if state["trust"] < fixture["unlockTrust"]:
            reasons.append("locked_by_trust_at_stage_start")
        if fixture_id in GATE_ASSIGNMENT_FIXTURE_IDS and gate_assignment_level_at_start <= 0:
            reasons.append("gate_assignment_upgrade_not_owned_at_stage_start")
        if fixture_id in GATE_ASSIGNMENT_FIXTURE_IDS and strategy not in STRATEGY_GATE_ASSIGNMENT_POLICY:
            reasons.append("strategy_does_not_select_gate_assignment_policy")
        required_milestone = fixture.get("requiredCampaignMilestone")
        if required_milestone and required_milestone not in state["campaignMilestones"]:
            reasons.append("campaign_milestone_not_completed_at_stage_start")
        eligible_terminal_ids = [
            terminal_id for terminal_id, terminal_state in state["terminalStates"].items()
            if sum(item["fixtureId"] == fixture_id for item in (terminal_state.get("fixtures") or [])) < fixture["maximumInstancesPerTerminal"]
        ]
        if fixture_id in GATE_ASSIGNMENT_FIXTURE_IDS:
            eligible_terminal_ids = [
                terminal_id for terminal_id in eligible_terminal_ids
                if terminal_id in layout_by_terminal
                and _authored_gate_b(physical.find_layout(
                    content,
                    state["terminalStates"][terminal_id].get("layoutId")
                    or layout_by_terminal[terminal_id]["layoutIds"][state["terminalStates"][terminal_id].get("expansionLevel", 0)],
                )) is not None
            ]
            if not eligible_terminal_ids:
                reasons.append("no_authored_dual_gate_terminal_at_stage_start")
            required_pair_costs = [
                sum(
                    fixtures[pair_fixture_id]["costCredits"]
                    for pair_fixture_id in GATE_ASSIGNMENT_FIXTURE_IDS
                    if not any(
                        item["fixtureId"] == pair_fixture_id
                        for item in (state["terminalStates"][terminal_id].get("fixtures") or [])
                    )
                )
                for terminal_id in eligible_terminal_ids
            ]
            required_cost = min(required_pair_costs, default=fixture["costCredits"])
            if state["startingCredits"] < required_cost:
                reasons.append("insufficient_credits_for_gate_policy_fixture_pair_at_stage_start")
        elif state["startingCredits"] < fixture["costCredits"]:
            reasons.append("insufficient_credits_at_stage_start")
        if not eligible_terminal_ids:
            reasons.append("maximum_instances_reached_at_stage_start")
        purchases = sorted(
            (purchase for purchase in installed if purchase["fixtureId"] == fixture_id),
            key=lambda purchase: (purchase["sequence"], purchase["terminalId"]),
        )
        sequences = [purchase["sequence"] for purchase in purchases]
        first_sequence = sequences[0] if sequences else None
        if not fixture_purchases_enabled:
            status = "disabled_by_matched_counterfactual"
        elif purchases:
            status = "purchased"
        elif reasons:
            status = "blocked_at_stage_start"
        elif cycles <= 1:
            status = "available_no_between_cycle_opportunity"
        else:
            status = "available_no_purchase_within_horizon"
        output.append({
            "fixtureId": fixture_id,
            "strategyPolicyEnabled": fixture_purchases_enabled,
            "availableAtStageStart": not reasons,
            "stageStartReasons": reasons,
            "eligibleTerminalIdsAtStageStart": eligible_terminal_ids,
            "firstPurchaseSequence": first_sequence,
            "gapFromStageStartResolvedCycles": first_sequence - start_sequence if first_sequence is not None else None,
            "purchaseSequences": sequences,
            "gapsBetweenPurchaseSequences": [None, *(right - left for left, right in zip(sequences, sequences[1:]))] if sequences else [],
            "attemptResults": [attempt for attempt in attempts if attempt["fixtureId"] == fixture_id],
            "status": status,
        })
    return output


def _stress_diagnostics(
    results: list[dict[str, Any]], terminal_states: dict[str, dict[str, Any]],
    state: dict[str, Any], economy: dict[str, Any], cycles: int,
) -> dict[str, Any]:
    """Summarize caps, sinks, stock ownership, and shared-cycle margins for a stress horizon."""
    resolved = [result for result in results if result.get("resolved")]
    margins: dict[int, dict[str, int]] = {}
    by_terminal: dict[str, list[dict[str, Any]]] = {}
    for result in resolved:
        cycle = margins.setdefault(result["sequence"], {"operatingMargin": 0, "netOperatingCashFlowCredits": 0})
        cycle["operatingMargin"] += result.get("operatingMargin", 0)
        cycle["netOperatingCashFlowCredits"] += result.get("netOperatingCashFlowCredits", 0)
        by_terminal.setdefault(result["terminalId"], []).append(result)

    network = economy["networkOperations"]
    reputation_rule = network["routeReputation"]
    reputation_cap = reputation_rule["maximumLevel"]
    demand_cap = reputation_rule["maximumContractPeople"]
    reputation_cap_hits = sum(result.get("reputationAfter", 0) >= reputation_cap for result in resolved)
    demand_cap_hits = sum(result.get("demandPeople", 0) >= demand_cap for result in resolved)

    def count_after_first_cap(records: list[dict[str, Any]], field: str, cap: int) -> int:
        """Count later local cycles after the first capped observation."""
        ordered = sorted(records, key=lambda result: result["sequence"])
        first = next((result["sequence"] for result in ordered if result.get(field, 0) >= cap), None)
        return sum(result["sequence"] > first for result in ordered) if first is not None else 0

    credits_cap = economy["limits"]["maximumCredits"]
    first_credit_cap_sequence = next(
        (sequence for sequence in sorted(margins)
         if any(result.get("creditsAfter", 0) >= credits_cap
                for result in resolved if result["sequence"] == sequence)),
        None,
    )
    sequence_rows: dict[int, list[dict[str, Any]]] = {}
    for result in resolved:
        sequence_rows.setdefault(result["sequence"], []).append(result)
    maximum_warehouse = 0
    maximum_owned = 0
    maximum_per_good: dict[str, int] = {}
    for sequence_records in sequence_rows.values():
        final_warehouse = sequence_records[-1].get("warehouseAfter", {})
        warehouse_crates = sum(final_warehouse.values())
        maximum_warehouse = max(maximum_warehouse, *(
            sum(result.get("warehouseBeforeStockRunnerTransfer", {}).values())
            for result in sequence_records
        ), *(
            sum(result.get("warehouseAfter", {}).values())
            for result in sequence_records
        ))
        owned_by_good = dict(final_warehouse)
        for result in sequence_records:
            for good_id, quantity in result.get("inventoryAfter", {}).items():
                owned_by_good[good_id] = owned_by_good.get(good_id, 0) + quantity
        maximum_warehouse = max(maximum_warehouse, warehouse_crates)
        maximum_owned = max(maximum_owned, sum(owned_by_good.values()))
        for good_id, quantity in owned_by_good.items():
            maximum_per_good[good_id] = max(maximum_per_good.get(good_id, 0), quantity)
    maximum_par_by_good: dict[str, int] = {}
    for terminal_state in terminal_states.values():
        for good_id, par in terminal_state.get("parLevels", {}).items():
            maximum_par_by_good[good_id] = max(maximum_par_by_good.get(good_id, 0), par)
    final_owned_by_good = dict(state["warehouse"])
    for terminal_state in terminal_states.values():
        for good_id, quantity in terminal_state["inventory"].items():
            final_owned_by_good[good_id] = final_owned_by_good.get(good_id, 0) + quantity
    goods_by_id = {good["id"]: good for good in economy["goods"]}
    ending_inventory_value = sum(
        quantity * goods_by_id[good_id]["wholesaleCostCredits"]
        for good_id, quantity in final_owned_by_good.items() if good_id in goods_by_id
    )
    return {
        "analysisHorizon": {
            "cycleCount": cycles,
            "focusRotations": cycles // len(CONTRACT_SEQUENCE),
            "cycleDurationSeconds": network["cycleDurationSeconds"],
            "isContentMissionDuration": False,
        },
        "credits": {
            "maximumCreditsCap": credits_cap,
            "capHitCount": sum(result.get("creditsAfter", 0) >= credits_cap for result in resolved),
            "firstCapSequence": first_credit_cap_sequence,
            "cyclesAfterCap": sum(sequence > first_credit_cap_sequence for sequence in margins) if first_credit_cap_sequence is not None else 0,
        },
        "perCycleMargins": [{"sequence": sequence, **margins[sequence]} for sequence in sorted(margins)],
        "investmentSinks": {
            "researchCredits": sum(item["costCredits"] for item in state["purchases"]),
            "fixtureCredits": sum(item["costCredits"] for item in state["fixturePurchases"]),
            "inventoryOrderCashFlowCredits": state["inventoryOrdersCash"],
            "consumedStockWholesaleValueCredits": sum(result.get("stockWholesaleValue", 0) for result in resolved),
            "endingInventoryWholesaleValueCredits": ending_inventory_value,
        },
        "inventoryCaps": {
            "maximumWarehouseCrates": maximum_warehouse,
            "warehouseCapacityCrates": economy["limits"]["warehouseCapacityCrates"],
            "warehouseCapReached": maximum_warehouse >= economy["limits"]["warehouseCapacityCrates"],
            "maximumOwnedCrates": maximum_owned,
            "maximumOwnedInventoryCrates": economy["limits"]["maximumOwnedInventoryCrates"],
            "ownedCapReached": maximum_owned >= economy["limits"]["maximumOwnedInventoryCrates"],
            "maximumPerGoodCrates": maximum_per_good,
            "maximumCratesPerGood": economy["limits"]["maximumCratesPerGood"],
            "perGoodCapReached": any(value >= economy["limits"]["maximumCratesPerGood"] for value in maximum_per_good.values()),
            "maximumParByGood": maximum_par_by_good,
            "maximumStockParPerGood": economy["limits"]["maximumStockParPerGood"],
            "stockParCapReached": any(value >= economy["limits"]["maximumStockParPerGood"] for value in maximum_par_by_good.values()),
        },
        "claimsAndTransactions": {"claimCount": len(state["claims"]), "transactionCount": len(state["transactionIds"])},
        "reputation": {
            "cap": reputation_cap,
            "capHitCount": reputation_cap_hits,
            "cyclesAfterCap": sum(count_after_first_cap(records, "reputationAfter", reputation_cap) for records in by_terminal.values()),
            "terminalFinalLevels": {terminal_id: terminal["reputation"] for terminal_id, terminal in terminal_states.items()},
        },
        "demand": {
            "maximumContractPeople": demand_cap,
            "capHitCount": demand_cap_hits,
            "cyclesAfterCap": sum(count_after_first_cap(records, "demandPeople", demand_cap) for records in by_terminal.values()),
            "maximumObservedDemandPeople": max((result.get("demandPeople", 0) for result in resolved), default=0),
        },
    }


def _shared_cycle_performance(cycles: list[dict[str, Any]]) -> dict[int, dict[str, Any]]:
    """Aggregate terminal results by shared global sequence without averaging terminals."""
    grouped: dict[int, dict[str, Any]] = {}
    for result in cycles:
        if not result.get("resolved"):
            continue
        summary = grouped.setdefault(result["sequence"], {
            "seed": result["seed"],
            "operatingMargin": 0,
            "netOperatingCashFlowCredits": 0,
            "fareCredits": 0,
            "saleCredits": 0,
            "nominalFareCredits": 0,
            "nominalSaleCredits": 0,
            "forgoneFareCredits": 0,
            "forgoneSaleCredits": 0,
            "stockWholesaleValue": 0,
            "stockOrderCashFlow": 0,
            "activeTerminalCycleCount": 0,
        })
        if summary["seed"] != result["seed"]:
            raise ValueError(f"Network seed differs between terminals in shared cycle {result['sequence']}")
        for field in ("operatingMargin", "netOperatingCashFlowCredits", "fareCredits", "saleCredits",
                      "nominalFareCredits", "nominalSaleCredits", "forgoneFareCredits", "forgoneSaleCredits",
                      "stockWholesaleValue", "stockOrderCashFlow"):
            summary[field] += result.get(field, 0)
        summary["activeTerminalCycleCount"] += 1
    return grouped


def _demand_schedule_from_cycles(cycles: list[dict[str, Any]]) -> dict[tuple[int, str], list[dict[str, Any]]]:
    """Freeze exact authored party mixes by global sequence and terminal for matched runs."""
    return {
        (result["sequence"], result["terminalId"]): copy.deepcopy(result["demandIdentity"]["partyMix"])
        for result in cycles if result.get("resolved") and result.get("demandIdentity")
    }


def _validate_matched_demand_cycles(control_cycles: list[dict[str, Any]], treatment_cycles: list[dict[str, Any]]) -> None:
    """Require equal per-terminal demand identity for paired purchase scenarios."""
    def identities(cycles: list[dict[str, Any]]) -> dict[tuple[int, str], dict[str, Any]]:
        """Index resolved terminal-cycle demand identities by sequence and terminal."""
        return {
            (result["sequence"], result["terminalId"]): result["demandIdentity"]
            for result in cycles if result.get("resolved") and result.get("demandIdentity")
        }

    control = identities(control_cycles)
    treatment = identities(treatment_cycles)
    if control.keys() != treatment.keys():
        raise ValueError("Matched purchase scenarios have different active terminal-cycle identities")
    for key, control_identity in control.items():
        treatment_identity = treatment[key]
        for field in ("contractId", "layoutId", "seed", "partyMix", "demandPeople"):
            if treatment_identity.get(field) != control_identity.get(field):
                raise ValueError(f"Matched demand identity differs for terminal-cycle {key}: {field}")


def _try_research_purchase(
    strategy: str, terminal_id: str, economy: dict[str, Any], node_levels: dict[tuple[str, str], int],
    balance: int, purchases: list[dict[str, Any]], cycle_sequence: int, available_trust: int = 0,
    campaign_milestones: set[str] | None = None, protected_credits: int = 0,
) -> tuple[int, list[dict[str, Any]]]:
    """Buy the next affordable priority level within the strategy's available balance."""
    if strategy == "minimal":
        return balance, []
    nodes = {node["id"]: node for node in economy["researchNodes"]}
    made = []
    for node_id in _profile_priority(strategy):
        node = nodes[node_id]
        scope_id = "global" if node["purchaseScope"] == "campaign_global" else terminal_id
        key = (node_id, scope_id)
        current_level = node_levels.get(key, 0)
        if current_level >= node["maximumLevel"]:
            continue
        required_trust = node.get("unlock", {}).get("requiredTrust", 0)
        if required_trust > available_trust:
            continue
        required_milestone = node.get("unlock", {}).get("requiredCampaignMilestone")
        if required_milestone and required_milestone not in (campaign_milestones or set()):
            continue
        prerequisite_ok = all(
            node_levels.get((requirement["nodeId"], "global"), 0)
            + node_levels.get((requirement["nodeId"], terminal_id), 0) >= requirement["requiredLevel"]
            for requirement in node.get("prerequisites", [])
        )
        if not prerequisite_ok:
            continue
        cost = node["levelCostsCredits"][current_level]
        if strategy == "poor-but-recoverable" and balance - cost < 60:
            continue
        if balance - cost < protected_credits:
            continue
        node_levels[key] = current_level + 1
        record = {
            "cycleSequence": cycle_sequence,
            "nodeId": node_id,
            "scope": scope_id,
            "level": current_level + 1,
            "costCredits": cost,
        }
        purchases.append(record)
        made.append(record)
        balance -= cost
        break
    return balance, made


def _charter_score(results: list[dict[str, Any]], by_terminal: dict[str, dict[str, Any]], content: dict[str, Any]) -> dict[str, Any]:
    """Score the five-cycle, five-terminal Charter by unique people rather than percentages averaged per cycle."""
    resolved = [result for result in results if result.get("resolved")]
    generated = {person_id for result in resolved for person_id in result.get("generatedPersonIds", [])}
    on_time = {person_id for result in resolved for person_id in result.get("onTimePersonIds", [])}
    network_percent = 100 * len(on_time) / max(1, len(generated))
    terminal_percentages = {terminal_id: values["onTimePercent"] for terminal_id, values in by_terminal.items()}
    medal_rules = content["endgameSequence"]["medals"]
    achieved = [
        medal.title() for medal, rule in medal_rules.items()
        if network_percent >= rule["minimumNetworkOnTimePercent"]
        and all(value >= rule["minimumOnTimePercentEachTerminal"] for value in terminal_percentages.values())
    ]
    charter_rules = content["endgameSequence"]["networkExecution"]
    standby_start_blocked = charter_rules["standbyBlocksStart"] and any(result.get("mode") == "Standby" for result in results)
    return {
        "cycles": len({result["sequence"] for result in resolved}),
        "terminalCycleResults": len(resolved),
        "uniqueGeneratedPeople": len(generated),
        "uniqueOnTimePeople": len(on_time),
        "networkOnTimePercent": round(network_percent, 2),
        "terminalOnTimePercent": terminal_percentages,
        "thresholdCandidate": achieved[-1] if achieved else "none",
        "medalAward": "blocked_standby" if standby_start_blocked else "unverified_step_free_path_validation",
        "automationEntryRuleSatisfied": all(sum(result["sequence"] == sequence and result.get("mode") == "Automated" for result in resolved) == 4 for sequence in range(1, 6)),
    }


def _place_stock_order(strategy: str, wave: dict[str, Any], state: dict[str, Any], economy: dict[str, Any], sequence: int, terminal_id: str, terminal_state: dict[str, Any] | None = None, effects: dict[str, int] | None = None) -> int:
    """Place forecast-based orders under separate warehouse and owned-stock caps."""
    order_limit = {"minimal": 0, "infrastructure": 0, "commerce": 4, "automation": 0,
                   "balanced": 2, "poor-but-recoverable": 1, "optimized": 4}[strategy]
    if not order_limit:
        return 0
    goods = {good["id"]: good for good in economy["goods"]}
    demand: dict[str, int] = {}
    for request in wave["optionalRequests"].values():
        good_id = request.get("goodId")
        if good_id in goods:
            demand[good_id] = demand.get(good_id, 0) + 1
    limits = economy["limits"]
    terminal_state = terminal_state or {}
    effects = effects or {}
    total_inventory = sum(state["warehouse"].values())
    total_owned = total_inventory + sum(sum(terminal.get("inventory", {}).values()) for terminal in state["terminalStates"].values())
    remaining = stock_capacity_remaining(state["warehouse"], limits, total_owned, effects)
    order_limit += effects.get("stockOrderBatchCratesAdd", 0)
    ordered_crates = 0
    order_cost = 0
    ordered = []
    for good_id in sorted(demand):
        desired = min(demand[good_id], order_limit - ordered_crates)
        par_level = terminal_state.get("parLevels", {}).get(good_id)
        if par_level is not None:
            locally_held = terminal_state.get("inventory", {}).get(good_id, 0)
            desired = min(desired, max(0, par_level - locally_held - state["warehouse"].get(good_id, 0)))
        per_good_cap = min(
            limits["maximumCratesPerGood"], min(limits["maximumStockParPerGood"] + effects.get("maximumStockParPerGoodAdd", 0), limits["absoluteMaximumStockParPerGood"]),
            goods[good_id]["warehouseStackLimit"],
        )
        quantity = min(desired, per_good_cap - state["warehouse"].get(good_id, 0), remaining["warehouse"], remaining["owned"])
        while quantity > 0 and state["credits"] < quantity * goods[good_id]["wholesaleCostCredits"]:
            quantity -= 1
        if quantity <= 0:
            continue
        cost = quantity * goods[good_id]["wholesaleCostCredits"]
        claim_id = f"order:{sequence}:{terminal_id}:{good_id}"
        state["credits"], accepted = settle_once(state["claims"], claim_id, -cost, state["credits"], limits["maximumCredits"])
        if not accepted:
            continue
        state["warehouse"][good_id] = state["warehouse"].get(good_id, 0) + quantity
        total_inventory += quantity
        remaining["warehouse"] -= quantity
        remaining["owned"] -= quantity
        ordered_crates += quantity
        order_cost += cost
        ordered.append({"goodId": good_id, "quantity": quantity, "costCredits": cost})
    state["inventoryOrdersCash"] += order_cost
    state["stockOrders"].extend({"sequence": sequence, "terminalId": terminal_id, **item} for item in ordered)
    return order_cost


def _forecast_stock_par_levels(wave: dict[str, Any], economy: dict[str, Any]) -> dict[str, int]:
    """Set each forecast good's par to requested crates within authored per-good limits."""
    goods = {good["id"]: good for good in economy["goods"]}
    request_counts: dict[str, int] = {}
    for request in wave.get("optionalRequests", {}).values():
        good_id = request.get("goodId")
        if good_id in goods:
            request_counts[good_id] = request_counts.get(good_id, 0) + 1
    maximum_par = economy["limits"]["maximumStockParPerGood"]
    return {
        good_id: min(request_count, maximum_par, goods[good_id]["warehouseStackLimit"])
        for good_id, request_count in sorted(request_counts.items())
        if request_count > 0
    }


def _authored_gate_b(layout: dict[str, Any]) -> dict[str, Any] | None:
    """Return the prelaid Gate B definition when the authored layout provides one."""
    return next((gate for gate in layout.get("gates", []) if gate.get("id") == "gate-b"), None)


def _fixture_placement_candidates(
    fixture_id: str, terminal_id: str, layout: dict[str, Any], placements: list[dict[str, Any]],
    content: dict[str, Any], economy: dict[str, Any],
) -> list[dict[str, Any]]:
    """Return deterministic legal buildable placements for one proposed gate-policy fixture."""
    fixture_definitions = {fixture["id"]: fixture for fixture in economy["fixtures"]}
    fixture = fixture_definitions[fixture_id]
    geometry = physical.build_layout_geometry(layout, placements, fixture_definitions)
    buildable_cells = {
        physical.as_cell(cell, "buildable cell") for cell in layout.get("buildableCells", [])
    }
    reserved_cells = {
        physical.as_cell(record["cell"], "gate or entrance cell")
        for record in [*layout.get("gates", []), *layout.get("entrances", [])]
    }
    occupied_cells = set(geometry["blockedCells"])
    for existing in placements:
        occupied_cells.update(geometry["fixtureFootprints"][existing["instanceId"]])
    available_cells = buildable_cells - occupied_cells - reserved_cells
    gate_b = _authored_gate_b(layout)
    if fixture_id == "second-boarding-gate" and gate_b is not None:
        gate_cell = physical.as_cell(gate_b["cell"], "Gate B cell")
        available_cells = sorted(
            available_cells,
            key=lambda cell: (abs(cell[0] - gate_cell[0]) + abs(cell[1] - gate_cell[1]), cell[1], cell[0]),
        )
    elif fixture_id == "dispatch-board":
        desk = next((placement for placement in placements if placement["fixtureId"] == "ticket-desk"), None)
        desk_cell = physical.as_cell(desk["cell"], "ticket desk cell") if desk else (0, 0)
        available_cells = sorted(
            available_cells,
            key=lambda cell: (abs(cell[0] - desk_cell[0]) + abs(cell[1] - desk_cell[1]), cell[1], cell[0]),
        )
    else:
        available_cells = sorted(available_cells)

    candidates = []
    for cell in available_cells:
        orientations = (0,) if fixture["widthCells"] == fixture["depthCells"] else (0, 90)
        for orientation in orientations:
            candidate = {
                "fixtureId": fixture_id,
                "instanceId": f"network-{terminal_id}-{fixture_id}",
                "cell": {"x": cell[0], "y": cell[1]},
                "orientation": orientation,
            }
            footprint = physical.fixture_footprint(candidate, fixture)
            if not footprint <= buildable_cells or footprint & (occupied_cells | reserved_cells):
                continue
            try:
                physical.build_layout_geometry(layout, [*placements, candidate], fixture_definitions)
            except ValueError:
                continue
            candidates.append(candidate)
            return candidates
    return candidates


def _gate_assignment_pair_has_benefit(
    terminal: dict[str, Any], wave: dict[str, Any], content: dict[str, Any], economy: dict[str, Any],
    placements: list[dict[str, Any]], physical_effects: dict[str, Any], policy_id: str,
    assignment_limit: int,
) -> dict[str, Any] | None:
    """Require a matched policy-only improvement before purchasing either enabling fixture."""
    matched_physical_effects = {**physical_effects, "gateBInstalled": True}
    try:
        baseline = physical.simulate_physical_outcome(
            terminal, wave, content, economy, placements, physical_effects=matched_physical_effects,
        )
        treatment = physical.simulate_physical_outcome(
            terminal, wave, content, economy, placements, physical_effects=matched_physical_effects,
            gate_assignment_policy_id=policy_id, gate_assignment_limit=assignment_limit,
        )
    except ValueError:
        return None
    if treatment["onTimePeople"] < baseline["onTimePeople"]:
        return None
    if not any(party.get("assignedGateId") == "gate-b" for party in treatment["parties"]):
        return None
    baseline_arrival_ticks = sum(
        party["gateArrivalTick"] for party in baseline["parties"] if party.get("gateArrivalTick") is not None
    )
    treatment_arrival_ticks = sum(
        party["gateArrivalTick"] for party in treatment["parties"] if party.get("gateArrivalTick") is not None
    )
    has_benefit = (
        treatment["onTimePeople"] > baseline["onTimePeople"]
        or treatment_arrival_ticks < baseline_arrival_ticks
        or sum(sum(party["serviceWaitTicks"]) for party in treatment["parties"])
        < sum(sum(party["serviceWaitTicks"]) for party in baseline["parties"])
        or treatment["queueOverflowPartyCount"] < baseline["queueOverflowPartyCount"]
    )
    if not has_benefit:
        return None
    return {
        "waveId": wave.get("id"),
        "layoutId": terminal.get("layoutId"),
        "policyId": policy_id,
        "assignmentLimit": assignment_limit,
        "physicalEffects": matched_physical_effects,
        "comparisonBasis": "matched wave, layout and installed fixture placements; only policy ID and assignment budget vary",
        "benefitInterpretation": "Lower route-arrival ticks are operational evidence only; this model does not directly convert them to Credits or payback.",
        "baseline": {
            "policyId": None,
            "onTimePeople": baseline["onTimePeople"],
            "gateArrivalTickTotal": baseline_arrival_ticks,
            "serviceWaitTicks": sum(sum(party["serviceWaitTicks"]) for party in baseline["parties"]),
            "queueOverflowPartyCount": baseline["queueOverflowPartyCount"],
            "gateAssignmentCountsByGate": _gate_assignment_counts(baseline),
        },
        "treatment": {
            "policyId": policy_id,
            "onTimePeople": treatment["onTimePeople"],
            "gateArrivalTickTotal": treatment_arrival_ticks,
            "serviceWaitTicks": sum(sum(party["serviceWaitTicks"]) for party in treatment["parties"]),
            "queueOverflowPartyCount": treatment["queueOverflowPartyCount"],
            "gateAssignmentCountsByGate": _gate_assignment_counts(treatment),
        },
    }


def _find_gate_assignment_fixture_placement(
    fixture_id: str, mapping: dict[str, Any], terminal_state: dict[str, Any], wave: dict[str, Any],
    content: dict[str, Any], economy: dict[str, Any], physical_effects: dict[str, Any],
    policy_id: str | None, assignment_limit: int,
) -> tuple[dict[str, Any] | None, dict[str, Any] | None]:
    """Find one module placement only when the installed pair improves matched policy outcomes."""
    if policy_id not in {policy["id"] for policy in economy.get("gateAssignmentPolicies", [])}:
        return None, None
    if assignment_limit <= 0:
        return None, None
    layout_id = terminal_state.get("layoutId") or mapping["layoutIds"][terminal_state.get("expansionLevel", 0)]
    layout = physical.find_layout(content, layout_id)
    if _authored_gate_b(layout) is None:
        return None, None
    fixture_definitions = {fixture["id"]: fixture for fixture in economy["fixtures"]}
    placements = copy.deepcopy(terminal_state.get("fixtures") or physical.find_starting_fixtures(content, layout_id))
    fixture_ids = {placement["fixtureId"] for placement in placements}
    current_fixture = fixture_definitions[fixture_id]
    if sum(placement["fixtureId"] == fixture_id for placement in placements) >= current_fixture["maximumInstancesPerTerminal"]:
        return None, None

    def candidate_list(pair_fixture_id: str, current: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Keep existing owned placements fixed and enumerate only the missing pair member."""
        if pair_fixture_id in fixture_ids:
            return [next(placement for placement in placements if placement["fixtureId"] == pair_fixture_id)]
        if pair_fixture_id == fixture_id:
            return _fixture_placement_candidates(pair_fixture_id, mapping["terminalId"], layout, current, content, economy)
        return _fixture_placement_candidates(pair_fixture_id, mapping["terminalId"], layout, current, content, economy)

    terminal = {**mapping["terminal"], "layoutId": layout_id}
    for board_placement in candidate_list("dispatch-board", placements):
        board_present = "dispatch-board" in fixture_ids
        with_board = placements if board_present else [*placements, board_placement]
        for gate_placement in candidate_list("second-boarding-gate", with_board):
            gate_present = "second-boarding-gate" in fixture_ids
            pair_placements = with_board if gate_present else [*with_board, gate_placement]
            try:
                physical.build_layout_geometry(layout, pair_placements, fixture_definitions)
            except ValueError:
                continue
            evidence = _gate_assignment_pair_has_benefit(
                terminal, wave, content, economy, pair_placements, physical_effects,
                policy_id, assignment_limit,
            )
            if evidence is not None:
                placement = board_placement if fixture_id == "dispatch-board" else gate_placement
                return placement, evidence
    return None, None


def _find_legal_fixture_placement(
    fixture_id: str, mapping: dict[str, Any], terminal_state: dict[str, Any], wave: dict[str, Any],
    content: dict[str, Any], economy: dict[str, Any], gate_physical_effects: dict[str, Any] | None = None,
    gate_policy_id: str | None = None, gate_assignment_limit: int = 0,
) -> tuple[dict[str, Any] | None, dict[str, Any] | None]:
    """Choose a deterministic placement with a measured, non-worsening physical benefit."""
    if fixture_id in GATE_ASSIGNMENT_FIXTURE_IDS:
        return _find_gate_assignment_fixture_placement(
            fixture_id, mapping, terminal_state, wave, content, economy,
            gate_physical_effects or {}, gate_policy_id, gate_assignment_limit,
        )
    fixture_definitions = {fixture["id"]: fixture for fixture in economy["fixtures"]}
    fixture = fixture_definitions[fixture_id]
    placements = copy.deepcopy(terminal_state.get("fixtures") or physical.find_starting_fixtures(content, mapping["layoutIds"][0]))
    if sum(placement["fixtureId"] == fixture_id for placement in placements) >= fixture["maximumInstancesPerTerminal"]:
        return None, None
    layout_id = terminal_state.get("layoutId") or mapping["layoutIds"][terminal_state.get("expansionLevel", 0)]
    layout = physical.find_layout(content, layout_id)
    base_geometry = physical.build_layout_geometry(layout, placements, fixture_definitions)
    service_footprints = [
        base_geometry["fixtureFootprints"][placement["instanceId"]]
        for placement in placements if fixture_definitions[placement["fixtureId"]].get("kind") in {"service", "concession"}
    ]
    desk = next((placement for placement in placements if placement["fixtureId"] == "ticket-desk"), None)
    desk_cell = desk["cell"] if desk else {"x": 0, "y": 0}
    reserved_cells = {
        tuple(record["cell"][axis] for axis in ("x", "y"))
        for record in [*layout.get("gates", []), *layout.get("entrances", [])]
    }
    baseline_outcome = physical.simulate_physical_outcome(
        {**mapping["terminal"], "layoutId": layout_id}, wave, content, economy, placements,
    )
    exposed_cells = {tuple(cell[axis] for axis in ("x", "y")) for cell in layout.get("exposedCells", [])}
    candidates = []
    for cell in base_geometry["floorCells"] - base_geometry["blockedCells"] - reserved_cells:
        orientations = (0,) if fixture["widthCells"] == fixture["depthCells"] else (0, 90)
        for orientation in orientations:
            trial = {"fixtureId": fixture_id, "instanceId": f"network-{mapping['terminalId']}-{fixture_id}",
                     "cell": {"x": cell[0], "y": cell[1]}, "orientation": orientation}
            footprint = physical.fixture_footprint(trial, fixture)
            if fixture_id == "queue-rails" and not any(
                abs(rail_x - service_x) + abs(rail_y - service_y) == 1
                for rail_x, rail_y in footprint for service_cells in service_footprints
                for service_x, service_y in service_cells
            ):
                continue
            if fixture_id == "covered-walkway" and not (footprint & exposed_cells):
                continue
            if fixture_id == "ticket-kiosk":
                priority = (abs(cell[0] - desk_cell["x"]) + abs(cell[1] - desk_cell["y"]), cell[1], cell[0], orientation)
            elif fixture_id == "covered-walkway":
                priority = (-len(footprint & exposed_cells), cell[1], cell[0], orientation)
            else:
                priority = (-sum(
                    abs(rail_x - service_x) + abs(rail_y - service_y) == 1
                    for rail_x, rail_y in footprint for service_cells in service_footprints
                    for service_x, service_y in service_cells
                ), cell[1], cell[0], orientation)
            candidates.append((priority, trial))
    candidates.sort(key=lambda item: item[0])
    terminal = {**mapping["terminal"], "layoutId": layout_id}
    for _, placement in candidates:
        trial_placements = [*placements, placement]
        try:
            physical.build_layout_geometry(layout, trial_placements, fixture_definitions)
            outcome = physical.simulate_physical_outcome(terminal, wave, content, economy, trial_placements)
        except ValueError:
            continue
        if outcome["onTimePeople"] < baseline_outcome["onTimePeople"]:
            continue
        if fixture_id == "stock-runner":
            benefit = True
        elif fixture_id == "ticket-kiosk":
            benefit = any(placement["instanceId"] in party["serviceStartFixtureIds"] for party in outcome["parties"])
        elif fixture_id == "queue-rails":
            before_wait = sum(sum(party["serviceWaitTicks"]) for party in baseline_outcome["parties"])
            after_wait = sum(sum(party["serviceWaitTicks"]) for party in outcome["parties"])
            benefit = after_wait < before_wait or outcome["queueOverflowPartyCount"] < baseline_outcome["queueOverflowPartyCount"]
        else:
            before_arrivals = {party["partyId"]: party["gateArrivalTick"] for party in baseline_outcome["parties"]}
            benefit = any(
                before_arrivals[party["partyId"]] is not None
                and party["gateArrivalTick"] is not None
                and party["gateArrivalTick"] < before_arrivals[party["partyId"]]
                for party in outcome["parties"]
            )
        if not benefit:
            continue
        return placement, None
    return None, None


def _try_fixture_purchase(
    strategy: str, fixture_id: str, terminal_id: str, mapping: dict[str, Any], sequence: int,
    wave: dict[str, Any], terminal_state: dict[str, Any], state: dict[str, Any],
    content: dict[str, Any], economy: dict[str, Any],
) -> dict[str, Any] | None:
    """Purchase one strategy fixture when unlocked, affordable, and physically useful."""
    if fixture_id not in STRATEGY_FIXTURE_POLICY.get(strategy, ()):
        return None
    fixture = next(record for record in economy["fixtures"] if record["id"] == fixture_id)
    gate_policy_id = None
    gate_assignment_limit = 0
    gate_physical_effects: dict[str, Any] = {}
    if fixture_id in GATE_ASSIGNMENT_FIXTURE_IDS:
        layout_id = terminal_state.get("layoutId") or mapping["layoutIds"][terminal_state.get("expansionLevel", 0)]
        layout = physical.find_layout(content, layout_id)
        if _authored_gate_b(layout) is None:
            state["pendingFixturePurchaseAttempts"].setdefault(terminal_id, []).append({
                "sequence": sequence, "terminalId": terminal_id, "fixtureId": fixture_id,
                "status": "skipped", "reason": "layout_has_no_authored_gate_b",
            })
            return None
        gate_policy_id = STRATEGY_GATE_ASSIGNMENT_POLICY.get(strategy)
        node_levels = state.get("nodeLevels", {})
        if (
            gate_policy_id is None
            or node_levels.get(("automation-gate-assignment", "global"), 0) <= 0
        ):
            state["pendingFixturePurchaseAttempts"].setdefault(terminal_id, []).append({
                "sequence": sequence, "terminalId": terminal_id, "fixtureId": fixture_id,
                "status": "skipped", "reason": "gate_assignment_policy_not_unlocked",
            })
            return None
        gate_assignment_limit = _effect_values(economy, node_levels, terminal_id, False).get(
            "automatedGateAssignmentsPerShiftAdd", 0,
        )
        if gate_assignment_limit <= 0:
            state["pendingFixturePurchaseAttempts"].setdefault(terminal_id, []).append({
                "sequence": sequence, "terminalId": terminal_id, "fixtureId": fixture_id,
                "status": "skipped", "reason": "gate_assignment_budget_unavailable",
            })
            return None
        gate_physical_effects = _effect_values(economy, node_levels, terminal_id, False)
    if state["trust"] < fixture["unlockTrust"] or state["credits"] < fixture["costCredits"]:
        reason = "locked_by_trust" if state["trust"] < fixture["unlockTrust"] else "insufficient_credits"
        state["pendingFixturePurchaseAttempts"].setdefault(terminal_id, []).append({"sequence": sequence, "terminalId": terminal_id,
                                                                                    "fixtureId": fixture_id, "status": "skipped", "reason": reason})
        return None
    required_milestone = fixture.get("requiredCampaignMilestone")
    if required_milestone and required_milestone not in state.get("campaignMilestones", set()):
        state["pendingFixturePurchaseAttempts"].setdefault(terminal_id, []).append({"sequence": sequence, "terminalId": terminal_id,
                                                                                    "fixtureId": fixture_id, "status": "skipped",
                                                                                    "reason": "campaign_milestone_required",
                                                                                    "requiredCampaignMilestone": required_milestone})
        return None
    current_layout_id = terminal_state.get("layoutId") or mapping["layoutIds"][terminal_state.get("expansionLevel", 0)]
    current_placements = terminal_state.get("fixtures") or physical.find_starting_fixtures(content, current_layout_id)
    if sum(placement["fixtureId"] == fixture_id for placement in current_placements) >= fixture["maximumInstancesPerTerminal"]:
        state["pendingFixturePurchaseAttempts"].setdefault(terminal_id, []).append({"sequence": sequence, "terminalId": terminal_id,
                                                                                    "fixtureId": fixture_id, "status": "skipped",
                                                                                    "reason": "maximum_instances_reached"})
        return None
    if fixture_id in GATE_ASSIGNMENT_FIXTURE_IDS:
        fixture_by_id = {record["id"]: record for record in economy["fixtures"]}
        missing_pair_ids = {
            pair_fixture_id for pair_fixture_id in GATE_ASSIGNMENT_FIXTURE_IDS
            if not any(placement["fixtureId"] == pair_fixture_id for placement in current_placements)
        }
        pair_cost = sum(fixture_by_id[pair_fixture_id]["costCredits"] for pair_fixture_id in missing_pair_ids)
        if state["credits"] < pair_cost:
            state["pendingFixturePurchaseAttempts"].setdefault(terminal_id, []).append({
                "sequence": sequence, "terminalId": terminal_id, "fixtureId": fixture_id,
                "status": "skipped", "reason": "insufficient_credits_for_gate_policy_fixture_pair",
                "requiredPairCostCredits": pair_cost,
            })
            return None
    stock_runner_id = economy["networkOperations"].get("stockRunnerTransferFixtureId", "stock-runner")
    configured_pars = _forecast_stock_par_levels(wave, economy) if fixture_id == stock_runner_id else {}
    if fixture_id == stock_runner_id and not configured_pars:
        state["pendingFixturePurchaseAttempts"].setdefault(terminal_id, []).append({"sequence": sequence, "terminalId": terminal_id,
                                                                                    "fixtureId": fixture_id, "status": "skipped",
                                                                                    "reason": "no_forecasted_goods_for_par_configuration"})
        return None
    placement, gate_policy_comparison = _find_legal_fixture_placement(
        fixture_id, mapping, terminal_state, wave, content, economy,
        gate_physical_effects, gate_policy_id, gate_assignment_limit,
    )
    if placement is None:
        state["pendingFixturePurchaseAttempts"].setdefault(terminal_id, []).append({"sequence": sequence, "terminalId": terminal_id,
                                                                                    "fixtureId": fixture_id, "status": "skipped",
                                                                                    "reason": "no legal placement with measurable physical benefit"})
        return None
    transaction_id = network_transaction_id(sequence, terminal_id, placement["instanceId"], "fixture-purchase")
    state["credits"], accepted = settle_once(
        state["transactionIds"], transaction_id, -fixture["costCredits"], state["credits"],
        economy["limits"]["maximumCredits"],
    )
    if not accepted:
        return None
    terminal_state["fixtures"] = copy.deepcopy(
        terminal_state.get("fixtures") or physical.find_starting_fixtures(content, current_layout_id)
    )
    terminal_state["fixtures"].append(placement)
    if configured_pars:
        terminal_state.setdefault("parLevels", {}).update(configured_pars)
    purchase = {"sequence": sequence, "terminalId": terminal_id, "fixtureId": fixture["id"],
                "costCredits": fixture["costCredits"], "transactionId": transaction_id, "placement": placement}
    if gate_policy_comparison is not None:
        purchase["gatePolicyBenefitComparison"] = gate_policy_comparison
    if configured_pars:
        purchase["parLevelsConfigured"] = configured_pars
    state["fixturePurchases"].append(purchase)
    state["pendingFixturePurchases"].setdefault(terminal_id, []).append(purchase)
    state["pendingFixturePurchaseAttempts"].setdefault(terminal_id, []).append({**purchase, "status": "installed"})
    return purchase


def _run_cycle(
    strategy: str, mapping: dict[str, Any], contract: dict[str, Any], sequence: int,
    focus_terminal_id: str, terminal_state: dict[str, Any], state: dict[str, Any],
    content: dict[str, Any], economy: dict[str, Any],
    party_mix_override: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Simulate one terminal's generated contract, physical route, sales, and exact-once settlement."""
    terminal_id = mapping["terminalId"]
    automated = terminal_id != focus_terminal_id
    mode = terminal_state.get("mode", "Automated" if automated else "Focus")
    if mode == "Standby":
        return {"sequence": sequence, "terminalId": terminal_id, "mode": mode, "resolved": False, "creditsDelta": 0, "netOperatingCashFlowCredits": 0, "onTimePeople": 0, "totalPeople": 0, "fareCredits": 0, "saleCredits": 0, "stockConsumed": {}, "stockWholesaleValue": 0, "onTimePercent": 0, "missedParties": 0, "serviceWaitTicks": 0, "queueOverflowParties": 0, "seed": None, "gateAssignmentPolicyId": None, "gateAssignments": {}, "gateAssignmentCountsByGate": {"parties": {}, "people": {}}, "automatedGateAssignmentsUsed": 0}
    if mode not in {"Focus", "Automated"}:
        raise ValueError(f"Unsupported terminal operation mode: {mode}")
    claim_prefix = f"cycle:{sequence}:{terminal_id}:{contract['id']}"
    wave, seed = generate_cycle_wave(
        contract, terminal_id, sequence, terminal_state["reputation"], content, economy,
        state.get("campaignSeed", CAMPAIGN_SEED),
        state.get("openCycleSeed") if sequence == state.get("startingCycleSequence") else None,
        party_mix_override,
    )
    if f"{claim_prefix}:commit" in state["claims"]:
        return {"sequence": sequence, "terminalId": terminal_id, "mode": mode, "resolved": True, "contractId": contract["id"], "seed": seed, "layoutId": _layout_for_cycle(content, mapping, terminal_state.get("expansionLevel", 0)), "reputationBefore": terminal_state["reputation"], "reputationAfter": terminal_state["reputation"], "demandPeople": wave["generatedPeople"], "onTimePeople": 0, "onTimePercent": 0, "missedParties": 0, "serviceWaitTicks": 0, "queueOverflowParties": 0, "fareCredits": 0, "saleCredits": 0, "stockConsumed": {}, "stockWholesaleValue": 0, "operatingMargin": 0, "netOperatingCashFlowCredits": 0, "inventoryAfter": dict(terminal_state.get("inventory", {})), "warehouseAfter": dict(state["warehouse"]), "creditsBefore": state["credits"], "creditsAfter": state["credits"], "creditsDelta": 0, "masteryRecoveryAvailable": False, "campaignTrustEarned": 0, "purchases": [], "gateAssignmentPolicyId": None, "gateAssignments": {}, "gateAssignmentCountsByGate": {"parties": {}, "people": {}}, "automatedGateAssignmentsUsed": 0, "duplicateCommit": True}
    layout_id = _layout_for_cycle(content, mapping, terminal_state.get("expansionLevel", 0))
    layout_id = terminal_state.get("layoutId", layout_id)
    terminal = {**mapping["terminal"], "layoutId": layout_id}
    placements = copy.deepcopy(terminal_state.get("fixtures") or physical.find_starting_fixtures(content, mapping["layoutIds"][0]))
    effects = _effect_values(economy, state["nodeLevels"], terminal_id, automated)
    gate_fixture_installed = any(placement["fixtureId"] == "second-boarding-gate" for placement in placements)
    dispatch_board_installed = any(placement["fixtureId"] == "dispatch-board" for placement in placements)
    policy_id = terminal_state.get("automationPolicies", {}).get("gate-assignment")
    gate_policy = next(
        (policy for policy in economy.get("gateAssignmentPolicies", []) if policy["id"] == policy_id),
        None,
    )
    gate_policy_node_id = gate_policy.get("unlockedByNodeId") if gate_policy else None
    gate_policy_node = next(
        (node for node in economy["researchNodes"] if node["id"] == gate_policy_node_id),
        None,
    )
    gate_policy_scope = (
        "global" if gate_policy_node and gate_policy_node.get("purchaseScope") == "campaign_global"
        else terminal_id
    )
    gate_policy_level = state["nodeLevels"].get((gate_policy_node_id, gate_policy_scope), 0)
    allowed_policy_ids = {policy["id"] for policy in economy.get("gateAssignmentPolicies", [])}
    if (
        policy_id not in allowed_policy_ids
        or gate_policy is None
        or gate_policy_node is None
        or gate_policy_level <= 0
        or not dispatch_board_installed
    ):
        policy_id = None
    gate_assignment_limit = effects.get("automatedGateAssignmentsPerShiftAdd", 0) if policy_id else 0
    if gate_assignment_limit <= 0:
        policy_id = None
        gate_assignment_limit = 0
    physical_effects = {**effects, "gateBInstalled": gate_fixture_installed}
    stock_order_cash = state.get("pendingStockOrderCash", {}).get(terminal_id, 0)
    inventory = terminal_state.setdefault("inventory", {})
    goods = {good["id"]: good for good in economy["goods"]}
    warehouse_before_transfer = dict(state["warehouse"])
    stock_runner_id = economy["networkOperations"].get("stockRunnerTransferFixtureId", "stock-runner")
    stock_runner_installed = any(placement["fixtureId"] == stock_runner_id for placement in placements)
    configured_pars = {
        good_id: min(par, economy["limits"]["maximumStockParPerGood"], economy["limits"]["maximumCratesPerGood"], goods[good_id]["warehouseStackLimit"])
        for good_id, par in terminal_state.get("parLevels", {}).items()
        if good_id in goods and type(par) is int and par > 0
    }
    stock_runner_enabled = stock_runner_installed and bool(configured_pars)
    transfer_limit = (
        economy["networkOperations"].get("stockRunnerBaseCratesPerTerminalCycle", 4)
        + effects.get("stockRunnerCratesPerCycleAdd", 0)
    ) if stock_runner_enabled else 0
    transferred_crates = 0
    transfer_skipped_reason = None
    if not stock_runner_installed:
        transfer_skipped_reason = "stock_runner_fixture_missing"
    elif not configured_pars:
        transfer_skipped_reason = "stock_runner_par_unconfigured"
    elif transfer_limit <= 0:
        transfer_skipped_reason = "stock_runner_transfer_capacity_zero"
    for request in sorted(wave["optionalRequests"].values(), key=lambda item: item.get("goodId", "")):
        good_id = request.get("goodId")
        par_target = configured_pars.get(good_id, 0)
        if (not stock_runner_enabled or good_id not in goods or transferred_crates >= transfer_limit
                or inventory.get(good_id, 0) >= par_target or state["warehouse"].get(good_id, 0) <= 0):
            continue
        inventory[good_id] = inventory.get(good_id, 0) + 1
        state["warehouse"][good_id] -= 1
        transferred_crates += 1
    if stock_runner_enabled and not transferred_crates:
        transfer_skipped_reason = "no_matching_warehouse_stock_or_requests_below_par"
    wave["availableStock"] = dict(inventory)
    outcome = physical.simulate_physical_outcome(
        terminal, wave, content, economy, placements, physical_effects,
        gate_assignment_policy_id=policy_id,
        gate_assignment_limit=gate_assignment_limit,
    )
    gate_assignment_counts_by_gate = _gate_assignment_counts(outcome)
    boardings_by_gate = outcome.get("boardingsByGateByDeparture")
    if boardings_by_gate is None:
        boardings_by_gate = [
            {
                "departureIndex": departure.get("departureIndex"),
                "gateId": departure["gateId"],
                "cutoffTick": departure.get("cutoffTick"),
                "capacityPeople": departure["capacityPeople"],
                "boardedPartyIds": departure.get("boardedPartyIds", []),
                "boardedPeople": departure.get("boardedPeople", 0),
                "missedPartyIds": departure.get("missedPartyIds", []),
            }
            for departure in outcome.get("boardingsByDeparture", [])
            if departure.get("gateId") is not None
        ]
    optional_results = outcome.get("optionalServiceResults", [])
    on_time_ids = [person for party in outcome["parties"] if party["onTime"] for person in party["memberIds"]]
    generated_person_ids = [person for party in outcome["parties"] for person in party["memberIds"]]
    total_people = outcome["totalPeople"]
    on_time_percent = (len(on_time_ids) * 100) // total_people if total_people else 0
    unclaimed_fares = [person_id for person_id in on_time_ids if network_claim_id(sequence, terminal_id, person_id, "fare") not in state["claims"]]
    nominal_fare_credits = economy["campaign"]["creditsPerOnTimePerson"] * len(unclaimed_fares)
    previous_balance = state["credits"]
    state["credits"], accepted = settle_once(state["claims"], f"{claim_prefix}:fare-batch", nominal_fare_credits, state["credits"], economy["limits"]["maximumCredits"])
    if not accepted:
        nominal_fare_credits = 0
    else:
        state["claims"].update(network_claim_id(sequence, terminal_id, person_id, "fare") for person_id in unclaimed_fares)
    fare_credits = state["credits"] - previous_balance
    forgone_fare_credits = nominal_fare_credits - fare_credits
    requests = wave["optionalRequests"]
    stock_consumed: dict[str, int] = {}
    sale_credits = 0
    nominal_sale_credits = 0
    for party_id, request in sorted(requests.items()):
        good_id = request.get("goodId")
        service_result = next((item for item in optional_results if item.get("partyId") == party_id), None)
        if service_result is None or service_result.get("completed") is not True or good_id not in goods:
            continue
        person_claim = network_claim_id(sequence, terminal_id, party_id, "sale")
        stock_claim = network_claim_id(sequence, terminal_id, party_id, "stock-consumption")
        if person_claim in state["claims"] or stock_claim in state["claims"]:
            continue
        balance_before_sale = state["credits"]
        state["credits"], sale_accepted = settle_once(
            state["claims"], person_claim, goods[good_id]["salePriceCredits"],
            state["credits"], economy["limits"]["maximumCredits"],
        )
        if sale_accepted:
            inventory[good_id] -= 1
            stock_consumed[good_id] = stock_consumed.get(good_id, 0) + 1
            credited_sale = state["credits"] - balance_before_sale
            nominal_sale_credits += goods[good_id]["salePriceCredits"]
            sale_credits += credited_sale
            state["claims"].add(stock_claim)
    forgone_sale_credits = nominal_sale_credits - sale_credits
    stock_value = sum(goods[good_id]["wholesaleCostCredits"] * count for good_id, count in stock_consumed.items())
    before_rep = terminal_state["reputation"]
    terminal_state["reputation"], terminal_state["qualifyingStreak"] = recoverable_reputation(
        terminal_state["reputation"], on_time_percent, terminal_state["qualifyingStreak"], economy,
    )
    state["claims"].add(f"{claim_prefix}:commit")
    return {
        "sequence": sequence,
        "terminalId": terminal_id,
        "mode": mode,
        "resolved": True,
        "contractId": contract["id"],
        "seed": seed,
        "layoutId": layout_id,
        "demandIdentity": {
            "sequence": sequence,
            "terminalId": terminal_id,
            "contractId": contract["id"],
            "layoutId": layout_id,
            "seed": seed,
            "partyMix": wave["partyMix"],
            "demandPeople": total_people,
            "fixedPartyMixOverride": party_mix_override is not None,
        },
        "reputationBefore": before_rep,
        "reputationAfter": terminal_state["reputation"],
        "demandPeople": total_people,
        "onTimePeople": len(on_time_ids),
        "onTimePersonIds": on_time_ids,
        "generatedPersonIds": generated_person_ids,
        "onTimePercent": on_time_percent,
        "missedParties": len(outcome["missedParties"]),
        "missReasons": {reason: sum(1 for party in outcome["missedParties"] if party["reason"] == reason) for reason in sorted({party["reason"] for party in outcome["missedParties"]})},
        "boardedPeople": sum(departure["boardedPeople"] for departure in outcome["boardingsByDeparture"]),
        "boardingCapacityByGate": {
            departure["gateId"]: departure["capacityPeople"]
            for departure in boardings_by_gate
        },
        "boardingsByGateByDeparture": boardings_by_gate,
        "gateAssignmentPolicyId": outcome.get("gateAssignmentPolicyId"),
        "gateAssignments": outcome.get("gateAssignments", {}),
        "gateAssignmentCountsByGate": gate_assignment_counts_by_gate,
        "automatedGateAssignmentsUsed": outcome.get("automatedGateAssignmentsUsed", 0),
        "serviceWaitTicks": sum(sum(party["serviceWaitTicks"]) for party in outcome["parties"]),
        "ticketKioskServedParties": sum(
            f"network-{terminal_id}-ticket-kiosk" in party.get("serviceStartFixtureIds", [])
            for party in outcome["parties"]
        ),
        "fixturePurchases": state.get("pendingFixturePurchases", {}).get(terminal_id, []),
        "fixturePurchaseAttempts": state.get("pendingFixturePurchaseAttempts", {}).get(terminal_id, []),
        "optionalServiceResults": optional_results,
        "queueOverflowParties": outcome["queueOverflowPartyCount"],
        "fareCredits": fare_credits,
        "nominalFareCredits": nominal_fare_credits,
        "forgoneFareCredits": forgone_fare_credits,
        "saleCredits": sale_credits,
        "nominalSaleCredits": nominal_sale_credits,
        "forgoneSaleCredits": forgone_sale_credits,
        "stockConsumed": stock_consumed,
        "stockWholesaleValue": stock_value,
        "operatingMargin": fare_credits + sale_credits - stock_value,
        "netOperatingCashFlowCredits": fare_credits + sale_credits - stock_order_cash,
        "inventoryAfter": dict(inventory),
        "warehouseAfter": dict(state["warehouse"]),
        "warehouseBeforeStockRunnerTransfer": warehouse_before_transfer,
        "stockOrderCashFlow": stock_order_cash,
        "stockRunnerCratesTransferred": transferred_crates,
        "stockRunnerTransferEnabled": stock_runner_enabled,
        "stockRunnerTransferSkippedReason": transfer_skipped_reason,
        "creditsBefore": previous_balance,
        "creditsAfter": state["credits"],
        "creditsDelta": state["credits"] - previous_balance,
        "masteryRecoveryAvailable": False,
        "campaignTrustEarned": 0,
        "purchases": [],
    }


def _physical_fixture_placement(fixture: dict[str, Any]) -> dict[str, Any]:
    """Normalize save or simulator fixture fields to the physical engine shape."""
    return {
        "fixtureId": fixture["fixtureId"] if "fixtureId" in fixture else fixture["definitionId"],
        "instanceId": fixture["instanceId"],
        "cell": fixture["cell"] if "cell" in fixture else fixture["anchor"],
        "orientation": fixture["orientation"] if "orientation" in fixture else fixture["quarterTurns"] * 90,
    }


def _run_strategy(
    strategy: str, cycles: int, economy: dict[str, Any], content: dict[str, Any],
    checkpoint: dict[str, Any] | None = None, contract_override: str | None = None,
    fixture_purchases_enabled: bool = True,
    fixed_demand_schedule: dict[tuple[int, str], list[dict[str, Any]]] | None = None,
) -> dict[str, Any]:
    """Run a five-terminal strategy trace and snapshot early, mid, and late checkpoints."""
    all_records = _terminal_records(content)
    saved_terminal_by_id = {item["terminalId"]: item for item in (checkpoint or {}).get("commissionedTerminals", [])}
    records = _active_terminal_records(content, 5 if cycles == STRESS_CYCLE_COUNT else cycles, checkpoint)
    if not records:
        raise ValueError("The supplied save checkpoint has no commissioned terminal available for network operation")
    charter_blocked = cycles == 5 and checkpoint is not None and (
        len(records) != 5 or bool(checkpoint.get("standbyTerminalIds"))
    )
    contracts = {contract["id"]: contract for contract in content["networkContracts"]}
    if contract_override is not None and contract_override not in contracts:
        raise ValueError(f"Unknown network contract override: {contract_override}")
    state = {
        "credits": checkpoint["credits"] if checkpoint else economy["limits"]["startingCredits"],
        "startingCredits": checkpoint["credits"] if checkpoint else economy["limits"]["startingCredits"],
        "campaignSeed": checkpoint["campaignSeed"] if checkpoint else CAMPAIGN_SEED,
        "startingCycleSequence": checkpoint["cycleSequence"] if checkpoint else 1,
        "openCycleSeed": (checkpoint.get("openNetworkCycle") or {}).get("seed") if checkpoint else None,
        "trust": checkpoint["trust"] if checkpoint else 0,
        "campaignMilestones": set(checkpoint.get("campaignMilestones", [])) if checkpoint else set(),
        "claims": set(checkpoint.get("claims", [])) if checkpoint else set(),
        "transactionIds": set(checkpoint.get("transactionIds", [])) if checkpoint else set(),
        "nodeLevels": {},
        "warehouse": dict(checkpoint["warehouse"] if checkpoint else economy["startingInventory"]),
        "inventoryOrdersCash": 0,
        "stockOrders": [],
        "pendingStockOrderCash": {},
        "masteryRecovery": 0,
        "results": [],
        "purchases": [],
        "fixturePurchases": [],
        "pendingFixturePurchases": {},
        "pendingFixturePurchaseAttempts": [],
    }
    terminal_states = {
        record["terminalId"]: {
            "reputation": saved_terminal_by_id[record["terminalId"]]["reputation"] if checkpoint else 0,
            "qualifyingStreak": saved_terminal_by_id[record["terminalId"]]["reputationProgressCycles"] if checkpoint else 0,
            "mode": saved_terminal_by_id[record["terminalId"]]["mode"] if checkpoint else "Automated",
            "savedMode": saved_terminal_by_id[record["terminalId"]]["mode"] if checkpoint else "Automated",
            "expansionLevel": len(saved_terminal_by_id[record["terminalId"]]["expansionIds"]) if checkpoint else 0,
            "layoutId": saved_terminal_by_id[record["terminalId"]]["layoutId"] if checkpoint else None,
            "fixtures": [
                _physical_fixture_placement(fixture)
                for fixture in saved_terminal_by_id[record["terminalId"]]["fixtures"]
            ] if checkpoint else None,
            "inventory": dict(saved_terminal_by_id[record["terminalId"]]["inventory"]) if checkpoint else {},
            "parLevels": {level["itemId"]: level["par"] for level in saved_terminal_by_id[record["terminalId"]]["parLevels"]} if checkpoint else {},
            "automationPolicies": _strategy_policies(
                strategy,
                saved_terminal_by_id[record["terminalId"]]["automationPolicies"] if checkpoint else {},
            ),
        }
        for record in records
    }
    state["terminalStates"] = terminal_states
    if charter_blocked:
        return {
            "strategy": strategy,
            "stage": "late",
            "cycleCount": 5,
            "commissionedTerminalCount": checkpoint["commissionedTerminalCount"],
            "operatingTerminalCount": len(records),
            "standbyTerminalIds": checkpoint.get("standbyTerminalIds", []),
            "uncommissionedTerminalIds": checkpoint["uncommissionedTerminalIds"],
            "cycles": [],
            "charterStartBlocked": True,
            "charterBlockReason": "Charter requires all five commissioned terminals and no Standby mode.",
            "balances": {"startingCredits": state["startingCredits"], "endingCredits": state["credits"]},
            "investment": {"researchPurchases": [], "researchCostCredits": 0, "fixturePurchases": [], "fixtureCostCredits": 0, "inventoryOrderCashFlowCredits": 0, "stockOrders": [], "expansionLevels": {}},
            "netOperatingMargin": 0,
            "firstPositiveNetworkCycle": None,
            "payback": {"directCrPayback": None, "paybackReason": "No matched investment counterfactual was run in this reference trace."},
            "masteryRecoveryCount": 0,
            "networkTrustEarned": 0,
            "terminalSummary": {},
            "remoteAutomatedTerminalCycles": 0,
            "standbyTerminalCycles": 0,
            "uniqueResearchDefinitions": 0,
            "researchPurchaseInstances": 0,
            "claimCount": 0,
            "transactionCount": len(state["transactionIds"]),
            "inventoryEnding": {terminal_id: terminal["inventory"] for terminal_id, terminal in terminal_states.items()},
            "fixturePurchaseAttempts": [],
            "gateAssignmentSummary": _gate_assignment_stage_summary(
                strategy, [], terminal_states, state["purchases"], state["fixturePurchases"], economy,
            ),
            "warehouseEnding": state["warehouse"],
            "warehouseEndingCrates": sum(state["warehouse"].values()),
            "charterScore": {"medalAward": "blocked_standby"},
            "campaignCheckpointStatus": "synthetic authored-campaign checkpoint; not a live save" if checkpoint.get("classification") == "synthetic_design_checkpoint" else "external version-3 checkpoint supplied",
        }
    if checkpoint:
        node_by_id = {node["id"]: node for node in economy["researchNodes"]}
        for saved_terminal in checkpoint["commissionedTerminals"]:
            for node_id, level in saved_terminal["upgradeLevels"].items():
                node = node_by_id.get(node_id)
                if node is not None:
                    scope_id = "global" if node["purchaseScope"] == "campaign_global" else saved_terminal["terminalId"]
                    state["nodeLevels"][(node_id, scope_id)] = max(level, state["nodeLevels"].get((node_id, scope_id), 0))
    for cycle_offset in range(cycles):
        sequence = state["startingCycleSequence"] + cycle_offset
        charter_cycle = content["endgameSequence"]["cycles"][cycle_offset % content["endgameSequence"]["cycleCount"]]
        focus_terminal_id = charter_cycle["focusTerminalId"]
        contract = contracts[contract_override or charter_cycle["networkContractId"]]
        open_cycle = (checkpoint or {}).get("openNetworkCycle")
        if contract_override is None and cycle_offset == 0 and open_cycle:
            contract = contracts[open_cycle["contractId"]]
            focus_terminal_id = open_cycle["focusTerminalId"]
        protected_fixture_credits = 0
        if fixture_purchases_enabled and strategy in STRATEGY_GATE_ASSIGNMENT_POLICY:
            focus_state = terminal_states[focus_terminal_id]
            focus_mapping = next(record for record in records if record["terminalId"] == focus_terminal_id)
            focus_layout_id = focus_state.get("layoutId") or focus_mapping["layoutIds"][focus_state.get("expansionLevel", 0)]
            gate_fixture_ids_missing = [
                fixture_id for fixture_id in GATE_ASSIGNMENT_FIXTURE_IDS
                if not any(item["fixtureId"] == fixture_id for item in (focus_state.get("fixtures") or []))
            ]
            gate_fixtures = {fixture["id"]: fixture for fixture in economy["fixtures"]}
            gate_policy_unlocked = (
                _authored_gate_b(physical.find_layout(content, focus_layout_id)) is not None
                and state["trust"] >= max(
                    (gate_fixtures[fixture_id]["unlockTrust"] for fixture_id in gate_fixture_ids_missing),
                    default=0,
                )
            )
            gate_node = next(node for node in economy["researchNodes"] if node["id"] == "automation-gate-assignment")
            gate_policy_unlocked = gate_policy_unlocked and state["trust"] >= gate_node["unlock"]["requiredTrust"]
            if gate_policy_unlocked:
                protected_fixture_credits = sum(gate_fixtures[fixture_id]["costCredits"] for fixture_id in gate_fixture_ids_missing)
        for record in records:
            terminal_id = record["terminalId"]
            terminal_state = terminal_states[terminal_id]
            terminal_state["mode"] = "Focus" if terminal_id == focus_terminal_id else ("Standby" if terminal_state.get("savedMode", "Automated").lower() == "standby" else "Automated")
            state["credits"], _ = _try_research_purchase(strategy, terminal_id, economy, state["nodeLevels"], state["credits"], state["purchases"], sequence, state["trust"], state["campaignMilestones"], protected_fixture_credits)
            terminal_state["expansionLevel"] = min(
                2,
                max(terminal_state.get("expansionLevel", 0), state["nodeLevels"].get(("east-wing-expansion", terminal_id), 0))
                + state["nodeLevels"].get(("second-east-wing-expansion", terminal_id), 0),
            )
            if terminal_state.get("expansionLevel", 0) > 0:
                terminal_state["layoutId"] = _layout_for_cycle(content, record, terminal_state["expansionLevel"])
        state["pendingStockOrderCash"] = {}
        state["pendingFixturePurchases"] = {}
        state["pendingFixturePurchaseAttempts"] = {}
        for record in records:
            terminal_id = record["terminalId"]
            terminal_state = terminal_states[terminal_id]
            if terminal_state["mode"] == "Standby":
                continue
            fixed_party_mix = (fixed_demand_schedule or {}).get((sequence, terminal_id))
            preview_wave, _ = generate_cycle_wave(
                contract, terminal_id, sequence, terminal_state["reputation"], content, economy,
                state["campaignSeed"], state.get("openCycleSeed") if sequence == state["startingCycleSequence"] else None,
                fixed_party_mix,
            )
            if fixture_purchases_enabled and cycle_offset > 0 and terminal_id == focus_terminal_id:
                for fixture_id in STRATEGY_FIXTURE_POLICY.get(strategy, ()):
                    _try_fixture_purchase(
                        strategy, fixture_id, terminal_id, record, sequence, preview_wave,
                        terminal_state, state, content, economy,
                    )
            effects = _effect_values(economy, state["nodeLevels"], terminal_id, terminal_id != focus_terminal_id)
            state["pendingStockOrderCash"][terminal_id] = _place_stock_order(
                strategy, preview_wave, state, economy, sequence, terminal_id, terminal_state, effects,
            )
        for record in records:
            terminal_id = record["terminalId"]
            terminal_state = terminal_states[terminal_id]
            result = _run_cycle(
                strategy, record, contract, sequence, focus_terminal_id, terminal_state,
                state, content, economy, (fixed_demand_schedule or {}).get((sequence, terminal_id)),
            )
            state["results"].append(result)
    results = state["results"]
    by_terminal = {}
    for record in records:
        terminal_results = [result for result in results if result["terminalId"] == record["terminalId"] and result["resolved"]]
        by_terminal[record["terminalId"]] = {
            "cycles": len(terminal_results),
            "totalPeople": sum(result["demandPeople"] for result in terminal_results),
            "onTimePeople": sum(result["onTimePeople"] for result in terminal_results),
            "onTimePercent": round(100 * sum(result["onTimePeople"] for result in terminal_results) / max(1, sum(result["demandPeople"] for result in terminal_results)), 2),
            "reputation": terminal_states[record["terminalId"]]["reputation"],
        }
    ending_owned_by_good = dict(state["warehouse"])
    for terminal_state in terminal_states.values():
        for good_id, quantity in terminal_state["inventory"].items():
            ending_owned_by_good[good_id] = ending_owned_by_good.get(good_id, 0) + quantity
    goods_by_id = {good["id"]: good for good in economy["goods"]}
    ending_inventory_wholesale_value = sum(
        quantity * goods_by_id[good_id]["wholesaleCostCredits"]
        for good_id, quantity in ending_owned_by_good.items() if good_id in goods_by_id
    )
    return {
        "strategy": strategy,
        "stage": next((name for name, count in STAGE_CYCLES.items() if count == cycles), "late-stress-20-cycle" if cycles == STRESS_CYCLE_COUNT else f"custom-{cycles}-cycle"),
        "cycleCount": cycles,
        "cycles": results,
        "balances": {"startingCredits": state["startingCredits"], "endingCredits": state["credits"]},
        "commissionedTerminalCount": checkpoint["commissionedTerminalCount"] if checkpoint else len(records),
        "operatingTerminalCount": len(records),
        "standbyTerminalIds": checkpoint.get("standbyTerminalIds", []) if checkpoint else [],
        "uncommissionedTerminalIds": checkpoint["uncommissionedTerminalIds"] if checkpoint else [record["terminalId"] for record in all_records if record["terminalId"] not in {active["terminalId"] for active in records}],
        "campaignCheckpointStatus": ("synthetic authored-campaign checkpoint; not a live save" if checkpoint.get("classification") == "synthetic_design_checkpoint" else "external version-3 checkpoint supplied") if checkpoint else "no campaign checkpoint supplied",
        "campaignCheckpointClassification": checkpoint.get("classification") if checkpoint else "isolated_economy_baseline",
        "campaignCheckpointMilestone": checkpoint.get("milestoneWaveId") if checkpoint else None,
        "campaignMilestoneEvidence": {
            "sourceField": "checkpoint.completedShiftIds plus checkpoint.unlockedIds",
            "completedShiftIds": checkpoint.get("completedShiftIds", []) if checkpoint else [],
            "derivedMilestoneIds": sorted(checkpoint.get("campaignMilestones", [])) if checkpoint else [],
            "unlockedIdsAreNotSoleEvidence": True,
        },
        "investment": {"researchPurchases": state["purchases"], "researchCostCredits": sum(item["costCredits"] for item in state["purchases"]), "fixturePurchases": state["fixturePurchases"], "fixtureCostCredits": sum(item["costCredits"] for item in state["fixturePurchases"]), "inventoryOrderCashFlowCredits": state["inventoryOrdersCash"], "stockOrders": state["stockOrders"], "expansionLevels": {terminal_id: terminal["expansionLevel"] for terminal_id, terminal in terminal_states.items()}},
        "gateAssignmentSummary": _gate_assignment_stage_summary(
            strategy, results, terminal_states, state["purchases"], state["fixturePurchases"], economy,
        ),
        "contractOverride": contract_override,
        "fixturePurchasesEnabled": fixture_purchases_enabled,
        "purchasePacing": _purchase_pacing_summary(
            strategy, checkpoint, state, results, economy, content, cycles, fixture_purchases_enabled,
        ),
        "netOperatingMargin": sum(result.get("operatingMargin", 0) for result in results),
        "firstPositiveNetworkCycle": _first_positive_network_cycle(results),
        "payback": {"directCrPayback": None, "paybackReason": "No matched investment counterfactual was run in this reference trace."},
        "masteryRecoveryCount": state["masteryRecovery"],
        "networkTrustEarned": 0,
        "terminalSummary": by_terminal,
        "remoteAutomatedTerminalCycles": sum(result.get("mode") == "Automated" and result["resolved"] for result in results),
        "standbyTerminalCycles": sum(result.get("mode") == "Standby" for result in results),
        "uniqueResearchDefinitions": len({record["nodeId"] for record in state["purchases"]}),
        "researchPurchaseInstances": len(state["purchases"]),
        "claimCount": len(state["claims"]),
        "transactionCount": len(state["transactionIds"]),
        "fixturePurchaseAttempts": [attempt for result in results for attempt in result.get("fixturePurchaseAttempts", [])],
        "inventoryEnding": {terminal_id: terminal["inventory"] for terminal_id, terminal in terminal_states.items()},
        "warehouseEnding": state["warehouse"],
        "warehouseEndingCrates": sum(state["warehouse"].values()),
        "endingInventoryWholesaleValueCredits": ending_inventory_wholesale_value,
        "uniqueOnTimePersonCountAcrossActiveTerminalCycles": len({person_id for result in results for person_id in result.get("onTimePersonIds", [])}),
        "charterScore": _charter_score(results, by_terminal, content) if cycles == 5 and contract_override is None else None,
        "stressDiagnostics": _stress_diagnostics(results, terminal_states, state, economy, cycles) if cycles == STRESS_CYCLE_COUNT else None,
    }


def build_synthetic_campaign_checkpoints() -> dict[str, Any]:
    """Build three reproducible checkpoints from fresh authored-campaign settlements."""
    checkpoint_adapter_spec = importlib.util.spec_from_file_location(
        "incremental_campaign_checkpoint_adapter", CHECKPOINT_ADAPTER_PATH,
    )
    if checkpoint_adapter_spec is None or checkpoint_adapter_spec.loader is None:
        raise ImportError(f"Could not load {CHECKPOINT_ADAPTER_PATH}")
    checkpoint_adapter_module = importlib.util.module_from_spec(checkpoint_adapter_spec)
    checkpoint_adapter_spec.loader.exec_module(checkpoint_adapter_module)
    return checkpoint_adapter_module.build_campaign_checkpoints()


def build_report(economy: dict[str, Any] | None = None, content: dict[str, Any] | None = None, checkpoint: dict[str, Any] | None = None) -> dict[str, Any]:
    """Build deterministic early/mid/late traces for each named strategy profile."""
    economy = economy or load_json(ECONOMY_PATH)
    content = content or load_json(CONTENT_PATH)
    validate_data_contract(economy, content)
    contract_text = CONTRACT_PATH.read_text(encoding="utf-8")
    revision_match = re.search(r"\*\*Revision:\*\*\s*([^\s]+)", contract_text)
    per_terminal_levels = sum(node["maximumLevel"] for node in economy["researchNodes"] if node["purchaseScope"] == "per_terminal")
    global_levels = sum(node["maximumLevel"] for node in economy["researchNodes"] if node["purchaseScope"] == "campaign_global")
    synthetic_checkpoints = None if checkpoint is not None else build_synthetic_campaign_checkpoints()
    checkpoint_by_stage = {
        item["milestoneWaveId"]: {
            **item["networkCheckpoint"],
            "classification": item["classification"],
            "milestoneWaveId": item["milestoneWaveId"],
            "balanceSource": item["balanceSource"],
            "sourceHashes": (synthetic_checkpoints or {}).get("sourceHashes", {}),
        }
        for item in (synthetic_checkpoints or {}).get("checkpoints", [])
    }
    stage_milestones = {"early": "TINBELL_06", "mid": "GULL_06", "late": "LANTERN_06"}
    scenarios = []
    for strategy in STRATEGIES:
        for stage in STAGES:
            stage_checkpoint = checkpoint or checkpoint_by_stage.get(stage_milestones[stage])
            scenarios.append(_run_strategy(strategy, STAGE_CYCLES[stage], economy, content, stage_checkpoint))
    late_checkpoint = checkpoint or checkpoint_by_stage.get("LANTERN_06")
    stress_scenarios = []
    for strategy in STRATEGIES:
        stress_run = _run_strategy(strategy, STRESS_CYCLE_COUNT, economy, content, late_checkpoint)
        stress_scenarios.append({
            "strategy": strategy,
            "stage": stress_run["stage"],
            "balances": stress_run["balances"],
            "stressDiagnostics": stress_run["stressDiagnostics"],
            "purchasePacing": stress_run["purchasePacing"],
            "fixturePurchaseAttempts": stress_run["fixturePurchaseAttempts"],
            "investment": stress_run["investment"],
            "commissionedTerminalCount": stress_run["commissionedTerminalCount"],
            "remoteAutomatedTerminalCycles": stress_run["remoteAutomatedTerminalCycles"],
            "claimCount": stress_run["claimCount"],
            "transactionCount": stress_run["transactionCount"],
            "campaignMilestoneEvidence": stress_run["campaignMilestoneEvidence"],
        })
    contract_comparisons = []
    for contract in content["networkContracts"]:
        without_purchases = _run_strategy(
            "infrastructure", STAGE_CYCLES["late"], economy, content, late_checkpoint,
            contract_override=contract["id"], fixture_purchases_enabled=False,
        )
        fixed_demand_schedule = _demand_schedule_from_cycles(without_purchases["cycles"])
        with_purchases = _run_strategy(
            "infrastructure", STAGE_CYCLES["late"], economy, content, late_checkpoint,
            contract_override=contract["id"], fixture_purchases_enabled=True,
            fixed_demand_schedule=fixed_demand_schedule,
        )
        _validate_matched_demand_cycles(without_purchases["cycles"], with_purchases["cycles"])
        with_cycles = _shared_cycle_performance(with_purchases["cycles"])
        without_cycles = _shared_cycle_performance(without_purchases["cycles"])
        def compact_counterfactual(scenario: dict[str, Any], cycle_performance: dict[int, dict[str, Any]]) -> dict[str, Any]:
            """Keep each matched run's economic outputs without duplicating party manifests."""
            return {
                "balances": scenario["balances"],
                "purchasePacing": scenario["purchasePacing"],
                "investment": scenario["investment"],
                "demandIdentities": [result["demandIdentity"] for result in scenario["cycles"] if result.get("demandIdentity")],
                "cyclePerformance": [
                    {"sequence": sequence, **cycle_performance[sequence]}
                    for sequence in sorted(cycle_performance)
                ],
            }

        contract_comparisons.append({
            "contractId": contract["id"],
            "immutableCharterSequence": [item["networkContractId"] for item in content["endgameSequence"]["cycles"]],
            "comparison": "same campaign seed, sequence, terminal focus, and infrastructure research/stock policy; fixture purchases enabled versus disabled",
            "fixedDemandSchedule": "treatment uses the control run's exact per-terminal party mix for each shared sequence; strategic demand growth remains in the main strategy/stress traces",
            "fixturePurchasesEnabled": compact_counterfactual(with_purchases, with_cycles),
            "fixturePurchasesDisabled": compact_counterfactual(without_purchases, without_cycles),
            "matchingCycleSeeds": [
                {"sequence": sequence,
                 "seedMatch": with_cycles[sequence]["seed"] == without_cycles[sequence]["seed"],
                 "demandPeopleByTerminal": {
                     result["terminalId"]: result["demandPeople"] for result in with_purchases["cycles"]
                     if result.get("resolved") and result["sequence"] == sequence
                 },
                 "demandPartyMixMatchByTerminal": {
                     result["terminalId"]: result["demandIdentity"]["partyMix"] == next(
                         other["demandIdentity"]["partyMix"] for other in without_purchases["cycles"]
                         if other.get("resolved") and other["sequence"] == sequence and other["terminalId"] == result["terminalId"]
                     ) for result in with_purchases["cycles"]
                     if result.get("resolved") and result["sequence"] == sequence
                 },
                 "demandPeopleMatchByTerminal": {
                     result["terminalId"]: result["demandPeople"] == next(
                         other["demandPeople"] for other in without_purchases["cycles"]
                         if other.get("resolved") and other["sequence"] == sequence and other["terminalId"] == result["terminalId"]
                     ) for result in with_purchases["cycles"]
                     if result.get("resolved") and result["sequence"] == sequence
                 },
                 "netOperatingCrPerShared180SecondCycleWithPurchases": with_cycles[sequence]["operatingMargin"],
                 "netOperatingCrPerShared180SecondCycleWithoutPurchases": without_cycles[sequence]["operatingMargin"],
                 "netOperatingCrPerActiveMinuteWithPurchases": with_cycles[sequence]["operatingMargin"] / (economy["networkOperations"]["cycleDurationSeconds"] / 60),
                 "netOperatingCrPerActiveMinuteWithoutPurchases": without_cycles[sequence]["operatingMargin"] / (economy["networkOperations"]["cycleDurationSeconds"] / 60),
                 "netOperatingCashFlowCrPerSharedCycleWithPurchases": with_cycles[sequence]["netOperatingCashFlowCredits"],
                 "netOperatingCashFlowCrPerSharedCycleWithoutPurchases": without_cycles[sequence]["netOperatingCashFlowCredits"],
                 "netOperatingCashFlowCrPerActiveMinuteWithPurchases": with_cycles[sequence]["netOperatingCashFlowCredits"] / (economy["networkOperations"]["cycleDurationSeconds"] / 60),
                 "netOperatingCashFlowCrPerActiveMinuteWithoutPurchases": without_cycles[sequence]["netOperatingCashFlowCredits"] / (economy["networkOperations"]["cycleDurationSeconds"] / 60),
                 "marginalOperatingCrPerSharedCycle": with_cycles[sequence]["operatingMargin"] - without_cycles[sequence]["operatingMargin"]}
                for sequence in sorted(set(with_cycles) & set(without_cycles))
            ],
            "allCycleSeedsMatch": bool(set(with_cycles) & set(without_cycles)) and all(
                with_cycles[sequence]["seed"] == without_cycles[sequence]["seed"]
                for sequence in set(with_cycles) & set(without_cycles)
            ),
        })
    return {
        "modelStatus": "design_reference_model_only",
        "sources": {
            "content_database.json": {"path": CONTENT_PATH.relative_to(GAME_SHEET_ROOT).as_posix(), "sha256": sha256_file(CONTENT_PATH)},
            "economy.json": {"path": ECONOMY_PATH.relative_to(GAME_SHEET_ROOT).as_posix(), "sha256": sha256_file(ECONOMY_PATH)},
            "no_purchase_campaign_simulator.py": {"path": Path(physical.__file__).relative_to(GAME_SHEET_ROOT).as_posix(), "sha256": sha256_file(Path(physical.__file__))},
            "incremental_network_simulator.py": {"path": Path(__file__).relative_to(GAME_SHEET_ROOT).as_posix(), "sha256": sha256_file(Path(__file__))},
            "INCREMENTAL_REDESIGN_CONTRACT.md": {"path": CONTRACT_PATH.relative_to(GAME_SHEET_ROOT).as_posix(), "revision": revision_match.group(1).rstrip(",") if revision_match else "unparsed", "sha256": sha256_file(CONTRACT_PATH)},
            "save_data.schema.json": {"path": "11_Technical_Architecture/schemas/save_data.schema.json", "sha256": sha256_file(GAME_SHEET_ROOT / "11_Technical_Architecture" / "schemas" / "save_data.schema.json")},
            "incremental_campaign_checkpoint_adapter.py": {"path": CHECKPOINT_ADAPTER_PATH.relative_to(GAME_SHEET_ROOT).as_posix(), "sha256": sha256_file(CHECKPOINT_ADAPTER_PATH)},
            "test_incremental_network_simulator.py": {"path": "05_Economy_and_Balancing/simulations/tests/test_incremental_network_simulator.py", "sha256": sha256_file(Path(__file__).with_name("tests") / "test_incremental_network_simulator.py")},
            "test_incremental_campaign_checkpoint_adapter.py": {"path": "05_Economy_and_Balancing/simulations/tests/test_incremental_campaign_checkpoint_adapter.py", "sha256": sha256_file(Path(__file__).with_name("tests") / "test_incremental_campaign_checkpoint_adapter.py")},
        },
        "configuration": {
            "campaignSeed": checkpoint["campaignSeed"] if checkpoint else CAMPAIGN_SEED,
            "stageCycles": STAGE_CYCLES,
            "cycleDurationSeconds": economy["networkOperations"]["cycleDurationSeconds"],
            "stressCycleCount": STRESS_CYCLE_COUNT,
            "stressHorizonDescription": "20 cycles = four full five-cycle focus rotations; an analysis horizon, not authored mission duration",
            "weatherMitigationContract": "D-045: coastal-rain=1 tick, coastal-squall=2 ticks on weather-rush; Coastal Cover removes one tick on all exposed cells and Covered Walkway removes one more only under its footprint, clamped at zero by the physical engine.",
            "commissionedTerminalCounts": {"early": 1, "mid": 3, "late": 5},
            "contractSequence": [item["networkContractId"] for item in content["endgameSequence"]["cycles"]],
            "terminalCount": 5,
            "departuresPerCycle": 2,
            "focusRotation": [item["focusTerminalId"] for item in content["endgameSequence"]["cycles"]],
            "remotePolicy": "saved mode Automated; same physical path/service/boarding rules",
            "campaignMasteryRecovery": "implemented in the shared authored-operation settlement API; network cycles award no Trust and do not claim mastery recovery",
            "stockOrderProfiles": {"minimal": "no orders", "infrastructure": "no orders", "commerce": "up to four forecast-requested crates per local operation", "automation": "no orders", "balanced": "up to two forecast-requested crates per local operation", "poor-but-recoverable": "up to one forecast-requested crate per local operation", "optimized": "up to four forecast-requested crates per local operation"},
            "fixturePurchaseProfiles": {
                "infrastructure": "between resolved cycles, attempt authored Queue Rails, ticket-kiosk, then Covered Walkway purchases in each eligible focus terminal; costs, Trust unlocks, and instance caps come from economy.json; each install requires a legal placement and measured physical benefit; unavailable attempts record a reason",
                "automation": "after the global gate-assignment level is owned, consider the Dispatch Board and Second Boarding Gate only at an authored dual-gate terminal; evaluate both installed against the same wave with balanced_gate_load off versus on; require the policy-only treatment to be non-worsening and to improve on-time people, route arrival time, service wait, or overflow before buying the pair",
                "balanced": "uses the same saved balanced_gate_load policy and matched Dispatch Board/Second Boarding Gate eligibility as automation",
                "optimized": "uses the same saved balanced_gate_load policy and matched Dispatch Board/Second Boarding Gate eligibility as automation",
            },
        "gatePolicyScreeningBenefitInterpretation": "A lower total route-arrival tick count is an operational screen only; direct monetary value is not modeled.",
        "gateAssignmentProfiles": {
                strategy: policy_id for strategy, policy_id in STRATEGY_GATE_ASSIGNMENT_POLICY.items()
            },
            "stockRunnerFixtureId": economy["networkOperations"].get("stockRunnerTransferFixtureId", "stock-runner"),
            "stockTransferRequiresFixtureAndPositivePar": True,
            "stockRunnerProfiles": {"commerce": "purchase Stock Runner when eligible, set per-good par to next-cycle forecast request counts capped by authored par/stack limits; stock orders remain separate CR actions", "automation": "purchase Stock Runner when eligible, set per-good par to next-cycle forecast request counts capped by authored par/stack limits; no stock orders are made by this profile"},
            "stockRunnerDesignDecision": "D-044: four-crate base transfer allowance is a capacity only when the paid Stock Runner fixture and positive configured par are present; research bonus applies only to automated terminal cycles as authored.",
            "contractComparisonPolicy": "Each authored network template is run on its own with fixture purchases enabled and disabled using identical campaign seed, shared cycle sequences, and exact control party mix per terminal-cycle; contract/layout/seed/demand identity must match. These counterfactuals are separate from the immutable five-slot Charter sequence.",
            "campaignCheckpointStatus": "external save payload supplied" if checkpoint else "synthetic authored-campaign checkpoints built from fresh settlement results; not a live save",
            "campaignCheckpointProvenance": synthetic_checkpoints,
            "payback": "not estimated without a matched counterfactual purchase policy",
        },
        "strategyCoverage": list(STRATEGIES),
        "stageCoverage": list(STAGES),
        "researchCatalog": {
            "definitionCount": len(economy["researchNodes"]),
            "uniqueLevelCount": sum(node["maximumLevel"] for node in economy["researchNodes"]),
            "perTerminalLevelDefinitions": per_terminal_levels,
            "campaignGlobalLevelDefinitions": global_levels,
            "maximumPerTerminalInstancesAcrossFiveTerminals": per_terminal_levels * 5,
            "maximumCampaignGlobalPurchaseInstances": global_levels,
            "maximumNetworkPurchaseInstances": per_terminal_levels * 5 + global_levels,
            "scopeLevelCostsCredits": {"per_terminal_per_terminal": sum(sum(node["levelCostsCredits"]) for node in economy["researchNodes"] if node["purchaseScope"] == "per_terminal"), "per_terminal_all_five": sum(sum(node["levelCostsCredits"]) * 5 for node in economy["researchNodes"] if node["purchaseScope"] == "per_terminal"), "campaign_global": sum(sum(node["levelCostsCredits"]) for node in economy["researchNodes"] if node["purchaseScope"] == "campaign_global")},
            "maximumNetworkPurchaseCostCredits": sum(sum(node["levelCostsCredits"]) * (5 if node["purchaseScope"] == "per_terminal" else 1) for node in economy["researchNodes"]),
            "synergyDefinitions": len(economy["synergies"]),
        },
        "limitations": LIMITATIONS,
        "scenarios": scenarios,
        "stressScenarios": stress_scenarios,
        "contractComparisons": contract_comparisons,
    }


def write_report(report: dict[str, Any], path: Path = REPORT_PATH) -> None:
    """Write stable Markdown with compact tables and complete machine-readable traces."""
    rows = [
        "# Incremental network simulation",
        "",
        "**Status:** deterministic design reference model; not runtime/player evidence.",
        "",
        "## Strategy results",
        "",
        "| Strategy | Stage | Cycles | CR end | Contribution margin | Net operating cash flow | On-time people / % | Missed parties | Wait ticks | Research cost | Fixture cost | Ending inventory value | First positive network cycle | Profile policy | Policy-active cycles | Gate B policy parties | Gate policy + pair cost CR |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---:|---:|---:|",
    ]
    for scenario in report["scenarios"]:
        resolved = [cycle for cycle in scenario["cycles"] if cycle.get("resolved")]
        people = sum(cycle["demandPeople"] for cycle in resolved)
        on_time = sum(cycle["onTimePeople"] for cycle in resolved)
        percent = 100 * on_time / people if people else 0
        net_cash = sum(cycle.get("netOperatingCashFlowCredits", 0) for cycle in resolved)
        gate_summary = scenario.get("gateAssignmentSummary", {})
        gate_costs = gate_summary.get("purchaseCostsCredits", {})
        gate_policy_cost = gate_costs.get("automation-gate-assignment", 0) + gate_costs.get("gatePolicyFixturePair", 0)
        rows.append(
            f"| {scenario['strategy']} | {scenario['stage']} | {scenario['cycleCount']} | "
            f"{scenario['balances']['endingCredits']} | {scenario['netOperatingMargin']} | {net_cash} | "
            f"{on_time} / {percent:.1f}% | {sum(cycle['missedParties'] for cycle in resolved)} | "
            f"{sum(cycle['serviceWaitTicks'] for cycle in resolved)} | {scenario['investment']['researchCostCredits']} | "
            f"{scenario['investment']['fixtureCostCredits']} | {scenario['endingInventoryWholesaleValueCredits']} | "
            f"{scenario['firstPositiveNetworkCycle'] or 'none'} | "
            f"{gate_summary.get('profilePolicyId') or 'none'} | "
            f"{gate_summary.get('policyActiveCycleCount', 0)} | "
            f"{gate_summary.get('policyPartyAssignmentsByGate', {}).get('gate-b', 0)} | "
            f"{gate_policy_cost} |"
        )
    rows.extend([
        "",
        "## Contract template counterfactuals",
        "",
        "Each row compares the same deterministic infrastructure profile with fixture purchases enabled and disabled. This selector is separate from the immutable Charter sequence; CR per active minute uses the authored 180-second shared cycle.",
        "",
        "| Contract | Fixture policy | Total contribution CR | Contribution CR / shared cycle | Contribution CR / active minute | Total operating cash flow CR | Seeds match |",
        "|---|---|---:|---:|---:|---:|:---:|",
    ])
    for comparison in report["contractComparisons"]:
        for policy, label in ((comparison["fixturePurchasesEnabled"], "enabled"),
                              (comparison["fixturePurchasesDisabled"], "disabled")):
            cycles = policy["cyclePerformance"]
            total_margin = sum(cycle["operatingMargin"] for cycle in cycles)
            shared_count = len(cycles)
            minute_count = shared_count * (report["configuration"]["cycleDurationSeconds"] / 60)
            total_cash = sum(cycle["netOperatingCashFlowCredits"] for cycle in cycles)
            rows.append(
                f"| {comparison['contractId']} | {label} | {total_margin} | "
                f"{total_margin / shared_count if shared_count else 0:.2f} | "
                f"{total_margin / minute_count if minute_count else 0:.2f} | {total_cash} | "
                f"{'yes' if comparison['allCycleSeedsMatch'] else 'no'} |"
            )
    rows.extend([
        "",
        "## 20-cycle late-network stress",
        "",
        "Four complete focus rotations are an analysis horizon, not authored mission duration. Detailed cap, claim, margin, and post-cap cycle evidence follows in the JSON record.",
        "",
        "| Strategy | Ending CR | CR-cap hits | Cycles after CR cap | Reputation cap hits | Cycles after reputation cap | Demand cap hits | Cycles after demand cap | Owned stock cap reached |",
        "|---|---:|---:|---:|---:|---:|---:|---:|:---:|",
    ])
    for scenario in report["stressScenarios"]:
        diagnostics = scenario["stressDiagnostics"]
        rows.append(
            f"| {scenario['strategy']} | {scenario['balances']['endingCredits']} | "
            f"{diagnostics['credits']['capHitCount']} | {diagnostics['credits']['cyclesAfterCap']} | "
            f"{diagnostics['reputation']['capHitCount']} | {diagnostics['reputation']['cyclesAfterCap']} | "
            f"{diagnostics['demand']['capHitCount']} | {diagnostics['demand']['cyclesAfterCap']} | "
            f"{'yes' if diagnostics['inventoryCaps']['ownedCapReached'] else 'no'} |"
        )
    rows.extend(["", "## Input hashes and model coverage", "", "```json", json.dumps({key: value for key, value in report.items() if key != "scenarios"}, sort_keys=True, ensure_ascii=False, indent=2), "```", "", "## Assumptions and limitations", ""])
    rows.extend(f"- {item}" for item in report["limitations"])
    rows.extend(["", "## Detailed scenario records", "", "```json", json.dumps(report["scenarios"], sort_keys=True, ensure_ascii=False, separators=(",", ":")), "```", ""])
    path.write_text("\n".join(rows), encoding="utf-8")


if __name__ == "__main__":
    write_report(build_report())
