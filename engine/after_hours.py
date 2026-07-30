import datetime
from typing import Dict, Any, List

def parse_after_hours_catalyst(
    ticker: str,
    filing_type: str,
    filing_timestamp_et: str,
    catalyst_headline: str,
    current_after_hours_price: float,
    atr_14: float
) -> Dict[str, Any]:
    """
    Parses post-close 8-Ks, Defense.gov contract awards (~5:00 PM ET), and pre-market gappers
    to set up Pre-Market / After-Hours Entry Zones before regular hours market open.
    """
    now_utc = datetime.datetime.now(datetime.timezone.utc).isoformat()
    
    # Calculate After-Hours / Pre-Market Entry Zone
    zone_lower = round(max(0.01, current_after_hours_price - (0.4 * atr_14)), 2)
    zone_upper = round(current_after_hours_price + (1.0 * atr_14), 2)

    return {
        "LOGGED_AT_UTC": now_utc,
        "TICKER": ticker.upper().strip(),
        "FILING_TYPE": filing_type.strip(),
        "FILING_TIMESTAMP_ET": filing_timestamp_et,
        "CATALYST_HEADLINE": catalyst_headline.strip(),
        "AFTER_HOURS_PRICE": current_after_hours_price,
        "AH_ENTRY_ZONE_LOWER": zone_lower,
        "AH_ENTRY_ZONE_UPPER": zone_upper,
        "AH_ENTRY_ZONE_FORMATTED": f"${zone_lower:.2f} - ${zone_upper:.2f}",
        "AH_TRIGGER_STATUS": "ACTIVE_PREMARKET_WATCH"
    }
