from typing import List, Dict, Any

def simulate_trade_outcomes(
    historical_trades: List[Dict[str, Any]]
) -> Dict[str, Any]:
    """
    Simulates historical trade outcomes across Branches A, B, C, D to compute performance metrics.
    """
    total_trades = len(historical_trades)
    if total_trades == 0:
        return {"total_trades": 0, "win_rate_pct": 0.0, "avg_return_pct": 0.0, "profit_factor": 0.0}

    total_return = 0.0
    wins = 0
    gross_gains = 0.0
    gross_losses = 0.0

    for trade in historical_trades:
        ret = trade.get("return_pct", 0.0)
        total_return += ret
        if ret > 0:
            wins += 1
            gross_gains += ret
        else:
            gross_losses += abs(ret)

    win_rate = (wins / total_trades) * 100.0
    avg_return = total_return / total_trades
    profit_factor = round(gross_gains / gross_losses, 2) if gross_losses > 0 else (round(gross_gains, 2) if gross_gains > 0 else 1.0)

    return {
        "total_trades": total_trades,
        "wins": wins,
        "losses": total_trades - wins,
        "win_rate_pct": round(win_rate, 2),
        "avg_return_pct": round(avg_return, 2),
        "profit_factor": profit_factor
    }
