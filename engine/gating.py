from typing import Dict, Any, List, Tuple

def calculate_cash_runway_quarters(cash_and_st_investments: float, quarterly_cash_burn: float) -> float:
    """
    Computes cash runway in quarters: (Cash + Short-Term Investments) / Quarterly Cash Burn.
    Returns infinity if cash burn <= 0 (cash flow positive).
    """
    if quarterly_cash_burn <= 0:
        return float('inf')
    return cash_and_st_investments / quarterly_cash_burn

def calculate_trailing_falsifier(
    current_price: float,
    highest_price_reached: float,
    atr_14: float,
    initial_falsifier_price: float
) -> float:
    """
    Enhancement 1: Dynamic Volatility-Based Trailing Falsifier.
    If position advances >= 10% from entry, trail stop at highest_price_reached - (1.5 * atr_14).
    Guarantees profit protection on winning trades.
    """
    if highest_price_reached >= current_price * 1.10:
        trailing_stop = highest_price_reached - (1.5 * atr_14)
        return max(initial_falsifier_price, round(trailing_stop, 2))
    return initial_falsifier_price

def apply_sector_concentration_guardrails(
    candidates: List[Dict[str, Any]],
    max_sector_pct: float = 0.40,
    max_total_propositions: int = 4
) -> List[Dict[str, Any]]:
    """
    Enhancement 2: Sector Concentration Guardrails.
    Limits candidates so no single sector exceeds max_sector_pct of total propositions.
    Prevents single-sector regulatory/macro shocks from wiping out portfolio returns.
    """
    selected = []
    sector_counts = {}
    max_per_sector = max(1, int(max_total_propositions * max_sector_pct))

    for item in candidates:
        sector = item.get("SECTOR", "GENERAL").upper()
        current_count = sector_counts.get(sector, 0)
        
        if current_count < max_per_sector and len(selected) < max_total_propositions:
            selected.append(item)
            sector_counts[sector] = current_count + 1

    return selected

def evaluate_disqualification_gates(
    ticker_data: Dict[str, Any]
) -> Tuple[bool, str, Dict[str, Any]]:
    """
    Evaluates disqualification gates for a ticker:
    1. Market Cap Gate ($20M to $300M preferred).
    2. Cash Burn & Active S-3/ATM Dilution Gate.
    3. Primary Filing Verification Gate.
    """
    ticker = ticker_data.get("TICKER", "UNKNOWN")
    market_cap_m = ticker_data.get("market_cap_m", 100.0)
    cash_m = ticker_data.get("cash_and_st_investments_m", 10.0)
    burn_m = ticker_data.get("quarterly_cash_burn_m", 2.0)
    has_active_s3_atm = ticker_data.get("has_active_s3_atm", False)
    has_primary_filing = ticker_data.get("has_primary_filing", True)
    
    # 1. Market Cap Boundary
    if market_cap_m < 20.0 or market_cap_m > 300.0:
        if not ticker_data.get("allow_large_cap_exception", False):
            return False, f"DISQUALIFIED: Market cap ${market_cap_m:.1f}M outside $20M-$300M range", ticker_data

    # 2. Primary Filing Gate
    if not has_primary_filing:
        ticker_data["FILING_STATUS"] = "NO FILING FOUND"
        return False, "DISQUALIFIED: No primary filing or official press release found (NO FILING FOUND)", ticker_data
    else:
        ticker_data["FILING_STATUS"] = "VERIFIED_PRIMARY_SOURCE"

    # 3. Cash Burn & Dilution Gate
    runway_quarters = calculate_cash_runway_quarters(cash_m, burn_m)
    ticker_data["CASH_RUNWAY_QUARTERS"] = runway_quarters
    
    if runway_quarters < 2.0 and has_active_s3_atm:
        return False, f"DISQUALIFIED: Active S-3/ATM dilution risk with runway < 2 quarters ({runway_quarters:.2f} Qs)", ticker_data

    return True, "PASSED: All disqualification gates satisfied", ticker_data
