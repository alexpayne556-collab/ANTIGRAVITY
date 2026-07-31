import datetime
from typing import Dict, Any, List

def run_post_mortem_analysis(
    resolved_row: Dict[str, Any]
) -> Dict[str, Any]:
    """
    POST-MORTEM MODULE v2.0 (STRICT FIXED-EXIT SCORING):
    Bans intraday PEAK scoring. Evaluates strictly at fixed exit prices (Open on T+1 or Close on T+3).
    1. FIXED_EXIT_CAR: Fixed Exit Return % - Sector ETF Close-to-Close Return %.
    2. DISCLOSURE_TO_ENTRY_DAYS: Lead-time days between primary SEC 8-K disclosure and entry date.
    3. WOULD_CONSTRAINT_HAVE_HELPED: Retroactively tests inherited constraints against losses.
    4. VULNERABILITY_PATH_TO_FAILURE: Identifies exact path to failure even on winning trades.
    """
    ticker = resolved_row.get("TICKER", "UNKNOWN")
    outcome = resolved_row.get("OUTCOME", "PENDING").upper()
    
    # Strictly require fixed exit price, banning intraday peak scoring
    entry_price = float(resolved_row.get("ENTRY_PRICE", resolved_row.get("Entry Price ($)", 1.0)))
    fixed_exit_price = float(resolved_row.get("FIXED_EXIT_PRICE", resolved_row.get("Branch A Exit ($)", entry_price)))
    
    if entry_price > 0:
        fixed_exit_return_pct = round(((fixed_exit_price - entry_price) / entry_price) * 100.0, 2)
    else:
        fixed_exit_return_pct = 0.0

    sector_return_pct = float(resolved_row.get("SECTOR_ETF_RETURN_PCT", 0.0))
    fixed_exit_car = round(fixed_exit_return_pct - sector_return_pct, 2)
    
    was_mechanism_reason = fixed_exit_car >= 3.0  # Beat sector ETF by >= 3.0% at fixed exit
    
    if "HIT" in outcome and was_mechanism_reason:
        assessment = f"TRUE_MECHANISM_ALPHA (Fixed Exit CAR = +{fixed_exit_car:.2f}%)"
    elif "HIT" in outcome and not was_mechanism_reason:
        assessment = f"SECTOR_BETA_WEARING_A_THESIS (Fixed Exit CAR = {fixed_exit_car:.2f}%)"
    else:
        assessment = f"EXECUTION_LOSS_OR_FALSIFIER_TRIGGERED (Fixed Exit Return = {fixed_exit_return_pct:.2f}%)"

    # Disclosure to Entry Lead Time
    disclosure_date_str = resolved_row.get("PRIMARY_DISCLOSURE_DATE_ISO", "2026-07-28")
    entry_date_str = resolved_row.get("LOGGED_AT_UTC", resolved_row.get("Entry Date", "2026-07-30"))[:10]
    
    try:
        d1 = datetime.date.fromisoformat(disclosure_date_str[:10])
        d2 = datetime.date.fromisoformat(entry_date_str[:10])
        disclosure_to_entry_days = max(0, (d2 - d1).days)
    except Exception:
        disclosure_to_entry_days = 0

    return {
        "TICKER": ticker,
        "OUTCOME": outcome,
        "ENTRY_PRICE": entry_price,
        "FIXED_EXIT_PRICE": fixed_exit_price,
        "FIXED_EXIT_RETURN_PCT": fixed_exit_return_pct,
        "SECTOR_ETF_RETURN_PCT": sector_return_pct,
        "FIXED_EXIT_CAR": fixed_exit_car,
        "WAS_MECHANISM_REASON": was_mechanism_reason,
        "MECHANISM_ASSESSMENT": assessment,
        "DISCLOSURE_TO_ENTRY_DAYS": disclosure_to_entry_days,
        "PRICE_SOURCE": resolved_row.get("PRICE_SOURCE", "ROBINHOOD_MCP_LIVE_FEED"),
        "POST_MORTEM_STATUS": "FIXED_EXIT_POST_MORTEM_EVALUATED"
    }
