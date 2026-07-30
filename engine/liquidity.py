from typing import Dict, Any, Tuple

SOURCE_CREDIBILITY_SCORES = {
    "SEC_EDGAR": 1.0,
    "FDA_DOCKET": 1.0,
    "SAM_GOV": 1.0,
    "DEFENSE_GOV": 1.0,
    "PR_NEWSWIRE": 0.85,
    "BUSINESS_WIRE": 0.85,
    "GLOBE_NEWSWIRE": 0.85,
    "STOCK_PROMOTION_BLOG": 0.0, # Excluded
    "UNVERIFIED_SOCIAL": 0.10
}

def calculate_max_position_size(
    account_equity: float,
    current_price: float,
    avg_daily_volume_20d: float,
    max_portfolio_risk_pct: float = 0.05,
    max_adv_percentage: float = 0.10
) -> Dict[str, Any]:
    """
    Blind Spot B Solution: Micro-cap liquidity & market impact model.
    Caps max position size at MIN(5% portfolio equity, 10% of 20-day Average Daily Volume).
    Prevents entering illiquid positions that cannot be exited without slippage.
    """
    if current_price <= 0 or avg_daily_volume_20d <= 0:
        return {"max_shares": 0, "max_dollar_amount": 0.0, "reason": "Invalid price or volume"}

    # 1. Portfolio Risk Limit (Max 5% of account equity)
    max_dollar_equity_limit = account_equity * max_portfolio_risk_pct
    max_shares_equity = max_dollar_equity_limit / current_price

    # 2. Market Liquidity Limit (Max 10% of 20-day ADV)
    max_shares_adv = avg_daily_volume_20d * max_adv_percentage
    max_dollar_adv = max_shares_adv * current_price

    # Binding Constraint
    binding_shares = int(min(max_shares_equity, max_shares_adv))
    binding_dollar = round(binding_shares * current_price, 2)
    
    constraint_type = "ADV_LIQUIDITY_CAP (10% ADV)" if max_shares_adv < max_shares_equity else "EQUITY_RISK_CAP (5% Portfolio)"

    return {
        "max_shares": binding_shares,
        "max_dollar_amount": binding_dollar,
        "constraint_type": constraint_type,
        "shares_by_equity_limit": int(max_shares_equity),
        "shares_by_adv_limit": int(max_shares_adv)
    }

def evaluate_source_credibility(source_type: str) -> Tuple[bool, float, str]:
    """
    Blind Spot E Solution: Source Credibility Scoring.
    Disqualifies paid stock promotion or unverified blog rumors.
    """
    score = SOURCE_CREDIBILITY_SCORES.get(source_type.upper(), 0.50)
    if score == 0.0:
        return False, 0.0, "DISQUALIFIED: Source identified as unverified stock promotion / paid PR"
    return True, score, f"PASSED: Source credibility score {score:.2f}"
