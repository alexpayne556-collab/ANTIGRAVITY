import datetime
from typing import Dict, Any, Optional

ALPHA_THRESHOLD_CAR_PCT = 3.0  # Standardized System Alpha Threshold (CAR >= +3.0%)

def run_post_mortem_analysis(
    resolved_row: Dict[str, Any]
) -> Dict[str, Any]:
    """
    POST-MORTEM MODULE v3.0 (STRICT PESSIMISTIC DEFAULTS):
    Pessimistic Default Rule: Every missing field returns UNCOMPUTABLE, UNVERIFIED, or None.
    Never default a missing benchmark to zero, a price source to verified, or a date to a fake string.
    """
    ticker = resolved_row.get("TICKER", "UNKNOWN")
    outcome = resolved_row.get("OUTCOME", "PENDING").upper()
    
    # 1. FIXED EXIT PRICE (BUG 3 FIX: No fallback to peak column)
    entry_price_raw = resolved_row.get("ENTRY_PRICE", resolved_row.get("Entry Price ($)"))
    fixed_exit_price_raw = resolved_row.get("FIXED_EXIT_PRICE")

    if entry_price_raw is None or fixed_exit_price_raw is None:
        return {
            "TICKER": ticker,
            "OUTCOME": outcome,
            "POST_MORTEM_STATUS": "NOT_SCOREABLE_MISSING_FIXED_EXIT_PRICE",
            "REASON": "Row lacks explicit entry price or fixed exit price. Peak-scoring fallback strictly prohibited."
        }

    entry_price = float(entry_price_raw)
    fixed_exit_price = float(fixed_exit_price_raw)

    if entry_price <= 0:
        return {
            "TICKER": ticker,
            "OUTCOME": outcome,
            "POST_MORTEM_STATUS": "NOT_SCOREABLE_INVALID_ENTRY_PRICE",
            "REASON": "Entry price is non-positive."
        }

    fixed_exit_return_pct = round(((fixed_exit_price - entry_price) / entry_price) * 100.0, 2)

    # 2. SECTOR BENCHMARK CAR (BUG 1 & BUG 4 FIX: Pessimistic benchmark handling)
    sector_return_raw = resolved_row.get("SECTOR_ETF_RETURN_PCT")
    if sector_return_raw is None or str(sector_return_raw).strip() in ["", "None", "NULL"]:
        fixed_exit_car = None
        was_mechanism_reason = False
        assessment = "UNCOMPUTABLE_MISSING_SECTOR_BENCHMARK"
    else:
        sector_return_pct = float(sector_return_raw)
        fixed_exit_car = round(fixed_exit_return_pct - sector_return_pct, 2)
        was_mechanism_reason = fixed_exit_car >= ALPHA_THRESHOLD_CAR_PCT
        
        if "HIT" in outcome and was_mechanism_reason:
            assessment = f"TRUE_MECHANISM_ALPHA (Fixed Exit CAR = +{fixed_exit_car:.2f}%)"
        elif "HIT" in outcome and not was_mechanism_reason:
            assessment = f"SECTOR_BETA_WEARING_A_THESIS (Fixed Exit CAR = {fixed_exit_car:.2f}%)"
        else:
            assessment = f"EXECUTION_LOSS_OR_FALSIFIER_TRIGGERED (Fixed Exit Return = {fixed_exit_return_pct:.2f}%)"

    # 3. DISCLOSURE TO ENTRY LEAD TIME (BUG 5 FIX: Return None if date missing)
    disclosure_date_raw = resolved_row.get("PRIMARY_DISCLOSURE_DATE_ISO")
    entry_date_raw = resolved_row.get("LOGGED_AT_UTC", resolved_row.get("Entry Date"))

    if not disclosure_date_raw or not entry_date_raw:
        disclosure_to_entry_days = None
    else:
        try:
            d1 = datetime.date.fromisoformat(str(disclosure_date_raw)[:10])
            d2 = datetime.date.fromisoformat(str(entry_date_raw)[:10])
            disclosure_to_entry_days = max(0, (d2 - d1).days)
        except Exception:
            disclosure_to_entry_days = None

    # 4. PRICE SOURCE PROVENANCE (BUG 2 FIX: Default to UNVERIFIED)
    price_source = resolved_row.get("PRICE_SOURCE", "UNVERIFIED_MISSING_SOURCE")

    return {
        "TICKER": ticker,
        "OUTCOME": outcome,
        "ENTRY_PRICE": entry_price,
        "FIXED_EXIT_PRICE": fixed_exit_price,
        "FIXED_EXIT_RETURN_PCT": fixed_exit_return_pct,
        "SECTOR_ETF_RETURN_PCT": sector_return_raw if sector_return_raw is None else float(sector_return_raw),
        "FIXED_EXIT_CAR": fixed_exit_car,
        "WAS_MECHANISM_REASON": was_mechanism_reason,
        "MECHANISM_ASSESSMENT": assessment,
        "DISCLOSURE_TO_ENTRY_DAYS": disclosure_to_entry_days,
        "PRICE_SOURCE": price_source,
        "POST_MORTEM_STATUS": "PESSIMISTIC_POST_MORTEM_EVALUATED"
    }
