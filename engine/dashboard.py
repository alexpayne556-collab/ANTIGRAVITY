import datetime
from typing import Dict, Any, List

def format_executive_briefing_card(candidate: Dict[str, Any]) -> str:
    """
    Formats a candidate into a 30-second actionable decision view for Alex & the user.
    """
    ticker = candidate.get("TICKER", "N/A")
    price = candidate.get("CURRENT_PRICE_VERIFIED", "0.00")
    event = candidate.get("EVENT", "N/A")
    horizon = candidate.get("HOLD_DESCRIPTION", candidate.get("HOLD_HORIZON", "Branch B"))
    target = candidate.get("EXPECTED_BAND", "N/A")
    falsifier = candidate.get("FALSIFIER", "N/A")
    source_url = candidate.get("SOURCE_URL", "N/A")
    regime = candidate.get("MACRO_REGIME", "NEUTRAL")
    mechanism = candidate.get("MECHANISM", "N/A")

    card = (
        f"┌──────────────────────────────────────────────────────────┐\n"
        f"│ PROPOSITION: {ticker:<6} | Current Price: ${price:<16} │\n"
        f"├──────────────────────────────────────────────────────────┤\n"
        f"│ • Catalyst Event: {event[:38]:<38} │\n"
        f"│ • Mechanism     : {mechanism[:38]:<38} │\n"
        f"│ • Hold Horizon  : {horizon[:38]:<38} │\n"
        f"│ • Target Band   : {target:<38} │\n"
        f"│ • Falsifier     : {falsifier[:38]:<38} │\n"
        f"│ • Macro Regime  : {regime:<38} │\n"
        f"│ • Primary Source: {source_url[:38]:<38} │\n"
        f"└──────────────────────────────────────────────────────────┘"
    )
    return card

def generate_master_dashboard_payload(
    propositions: List[Dict[str, Any]],
    theses: List[Dict[str, Any]],
    calibration_weights: Dict[str, Any],
    health_status: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Unified Dashboard & Front-End Payload Generator.
    Compiles active propositions, foresight theses, calibration weights, and system health
    into a clean JSON structure that can be consumed by a web front-end or terminal UI.
    """
    now_utc = datetime.datetime.now(datetime.timezone.utc).isoformat()
    return {
        "DASHBOARD_VERSION": "1.0.0",
        "GENERATED_AT_UTC": now_utc,
        "HEALTH_STATUS": health_status,
        "ACTIVE_PROPOSITIONS_COUNT": len(propositions),
        "PROPOSITIONS": propositions,
        "FORESIGHT_THESES_COUNT": len(theses),
        "FORESIGHT_THESES": theses,
        "CALIBRATION_WEIGHTS": calibration_weights
    }
