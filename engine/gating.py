from typing import Dict, Any, List, Tuple, Optional

def calculate_cash_runway_quarters(cash_and_st_investments: float, quarterly_cash_burn: float) -> float:
    if quarterly_cash_burn <= 0:
        return float('inf')
    return cash_and_st_investments / quarterly_cash_burn

def calculate_trailing_falsifier(
    current_price: float,
    highest_price_reached: float,
    atr_14: float,
    initial_falsifier_price: float
) -> float:
    if highest_price_reached >= current_price * 1.10:
        trailing_stop = highest_price_reached - (1.5 * atr_14)
        return max(initial_falsifier_price, round(trailing_stop, 2))
    return initial_falsifier_price

def apply_sector_concentration_guardrails(
    candidates: List[Dict[str, Any]],
    max_sector_pct: float = 0.40,
    max_total_propositions: int = 4
) -> List[Dict[str, Any]]:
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
    ticker = ticker_data.get("TICKER", "UNKNOWN")
    market_cap_m = ticker_data.get("market_cap_m", 100.0)
    cash_m = ticker_data.get("cash_and_st_investments_m", 10.0)
    burn_m = ticker_data.get("quarterly_cash_burn_m", 2.0)
    has_active_s3_atm = ticker_data.get("has_active_s3_atm", False)
    has_primary_filing = ticker_data.get("has_primary_filing", True)
    
    # STRICT MICRO-CAP BOUNDARY: $20M to $300M (No large cap overrides permitted)
    if market_cap_m < 20.0 or market_cap_m > 300.0:
        return False, f"DISQUALIFIED: Market cap ${market_cap_m:.1f}M outside $20M-$300M micro-cap boundary", ticker_data

    # Primary Filing Gate
    if not has_primary_filing:
        ticker_data["FILING_STATUS"] = "NO FILING FOUND"
        return False, "DISQUALIFIED: No primary filing or official press release found (NO FILING FOUND)", ticker_data
    else:
        ticker_data["FILING_STATUS"] = "VERIFIED_PRIMARY_SOURCE"

    # Cash Burn & Dilution Gate
    runway_quarters = calculate_cash_runway_quarters(cash_m, burn_m)
    ticker_data["CASH_RUNWAY_QUARTERS"] = runway_quarters
    
    if runway_quarters < 2.0 and has_active_s3_atm:
        return False, f"DISQUALIFIED: Active S-3/ATM dilution risk with runway < 2 quarters ({runway_quarters:.2f} Qs)", ticker_data

    return True, "PASSED: All disqualification gates satisfied", ticker_data
