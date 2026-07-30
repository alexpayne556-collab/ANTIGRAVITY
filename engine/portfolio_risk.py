from typing import Dict, Any

def calculate_zone_risk_position_size(
    account_equity: float,
    entry_zone_upper_price: float,
    falsifier_stop_price: float,
    avg_daily_volume_20d: float,
    max_account_risk_pct: float = 0.02
) -> Dict[str, Any]:
    """
    Calculates position sizing based on Zone Risk:
    Risk Per Share = entry_zone_upper_price - falsifier_stop_price.
    Caps dollar risk at max_account_risk_pct (e.g. 2% of account) and 10% ADV liquidity limit.
    """
    if entry_zone_upper_price <= falsifier_stop_price or entry_zone_upper_price <= 0:
        return {"max_shares": 0, "max_dollar_amount": 0.0, "risk_per_share": 0.0}

    risk_per_share = entry_zone_upper_price - falsifier_stop_price
    max_dollar_loss_allowed = account_equity * max_account_risk_pct

    # Shares based on risk per share
    shares_by_risk = int(max_dollar_loss_allowed / risk_per_share)
    dollar_amount_risk_based = shares_by_risk * entry_zone_upper_price

    # Cap at 10% 20-day ADV for micro-cap liquidity
    shares_by_adv = int(avg_daily_volume_20d * 0.10)

    final_shares = min(shares_by_risk, shares_by_adv)
    final_dollar_amount = round(final_shares * entry_zone_upper_price, 2)

    return {
        "max_shares": final_shares,
        "max_dollar_amount": final_dollar_amount,
        "risk_per_share": round(risk_per_share, 2),
        "total_dollar_risk_at_stop": round(final_shares * risk_per_share, 2),
        "constraint_applied": "ADV_LIQUIDITY_CAP" if shares_by_adv < shares_by_risk else "ACCOUNT_RISK_CAP (2% Risk)"
    }
