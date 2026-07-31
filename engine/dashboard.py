from typing import Dict, Any, List, Optional, Tuple

def validate_verified_price(candidate: Dict[str, Any]) -> Tuple[bool, Optional[str], Optional[str]]:
    """
    DEFECT 1 FIX: Price Verification Gate with Mandatory Timestamp & Source.
    Returns (is_valid, verified_price_str, error_reason).
    If price lacks a fetched_at timestamp or source, returns NULL.
    """
    price = candidate.get("CURRENT_PRICE_VERIFIED")
    timestamp = candidate.get("PRICE_FETCHED_AT_UTC")
    source = candidate.get("PRICE_SOURCE")

    if price is None or timestamp is None or source is None:
        return False, None, "PRICE NULLIFIED: Missing fetched_at timestamp or price source"

    if str(price).strip() in ["", "0.00", "NULL"]:
        return False, None, "PRICE NULLIFIED: Invalid numerical price"

    return True, f"${float(price):.2f} (via {source} @ {timestamp})", None

def format_executive_briefing_card(candidate: Dict[str, Any]) -> str:
    ticker = candidate.get("TICKER", "N/A")
    is_valid, price_display, err = validate_verified_price(candidate)
    price_str = price_display if is_valid else "NULL (UNVERIFIED)"
    
    event = candidate.get("EVENT", "N/A")
    horizon = candidate.get("HOLD_DESCRIPTION", candidate.get("HOLD_HORIZON", "Branch B"))
    target = candidate.get("EXPECTED_BAND", "N/A")
    falsifier = candidate.get("FALSIFIER", "N/A")
    source_url = candidate.get("SOURCE_URL", "N/A")
    regime = candidate.get("MACRO_REGIME", "UNAVAILABLE_REALTIME")
    mechanism = candidate.get("MECHANISM", "N/A")

    card = (
        f"┌──────────────────────────────────────────────────────────┐\n"
        f"│ PROPOSITION: {ticker:<6} | Verified Price: {price_str:<18} │\n"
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
    clean_propositions = []
    for p in propositions:
        is_valid, price_str, err = validate_verified_price(p)
        p_copy = dict(p)
        if not is_valid:
            p_copy["CURRENT_PRICE_VERIFIED"] = "NULL"
            p_copy["PRICE_VERIFICATION_STATUS"] = err
        clean_propositions.append(p_copy)

    return {
        "DASHBOARD_VERSION": "2.0.0",
        "HEALTH_STATUS": health_status,
        "ACTIVE_PROPOSITIONS_COUNT": len(clean_propositions),
        "PROPOSITIONS": clean_propositions,
        "FORESIGHT_THESES_COUNT": len(theses),
        "FORESIGHT_THESES": theses,
        "CALIBRATION_WEIGHTS": calibration_weights
    }
