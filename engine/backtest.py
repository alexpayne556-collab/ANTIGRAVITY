import math
from typing import List, Dict, Any, Tuple

def split_ledger_in_sample_out_of_sample(
    historical_rows: List[Dict[str, Any]],
    in_sample_ratio: float = 0.70
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """
    FACTOR ZOO DEFENSE: Splits historical ledger into 70% In-Sample (Tuning) 
    and 30% Out-of-Sample (Holdout Validation) to prevent data mining overfitting.
    """
    total = len(historical_rows)
    if total == 0:
        return [], []
    
    split_index = int(total * in_sample_ratio)
    in_sample = historical_rows[:split_index]
    out_of_sample = historical_rows[split_index:]
    
    return in_sample, out_of_sample

def calculate_t_statistic(win_rate: float, total_trades: int, null_hypothesis_rate: float = 0.50) -> float:
    """
    Calculates t-statistic for win rate against null hypothesis (50% coin flip).
    Enforces Harvey, Liu & Zhu (2016) threshold: t-stat > 3.0 required for multi-tested variants.
    """
    if total_trades <= 0:
        return 0.0
    p = win_rate
    p0 = null_hypothesis_rate
    se = math.sqrt((p0 * (1 - p0)) / total_trades)
    if se == 0:
        return 0.0
    return round((p - p0) / se, 2)

def evaluate_variant_holdout_validation(
    in_sample_rows: List[Dict[str, Any]],
    out_of_sample_rows: List[Dict[str, Any]],
    t_stat_threshold: float = 3.0
) -> Dict[str, Any]:
    """
    Validates a strategy variant on 30% unseen Out-of-Sample holdout data.
    Enforces t-stat > 3.0 threshold. If variant fails on holdout, it dies permanently.
    """
    # In-Sample Performance
    in_sample_wins = sum(1 for r in in_sample_rows if r.get("return_pct", 0) > 0)
    in_sample_total = len(in_sample_rows)
    in_sample_win_rate = (in_sample_wins / in_sample_total) if in_sample_total > 0 else 0.0

    # Out-of-Sample Performance
    oos_wins = sum(1 for r in out_of_sample_rows if r.get("return_pct", 0) > 0)
    oos_total = len(out_of_sample_rows)
    oos_win_rate = (oos_wins / oos_total) if oos_total > 0 else 0.0

    oos_t_stat = calculate_t_statistic(oos_win_rate, oos_total)
    passed_holdout = oos_win_rate > 0.50 and oos_t_stat >= t_stat_threshold

    return {
        "IN_SAMPLE_TOTAL": in_sample_total,
        "IN_SAMPLE_WIN_RATE": round(in_sample_win_rate, 4),
        "OUT_OF_SAMPLE_TOTAL": oos_total,
        "OUT_OF_SAMPLE_WIN_RATE": round(oos_win_rate, 4),
        "OUT_OF_SAMPLE_T_STAT": oos_t_stat,
        "T_STAT_THRESHOLD": t_stat_threshold,
        "PASSED_HOLDOUT_VALIDATION": passed_holdout,
        "VALIDATION_STATUS": "PASSED_HOLDOUT_GRADUATED" if passed_holdout else "FAILED_HOLDOUT_PERMANENT_DEATH"
    }

def simulate_trade_outcomes(
    historical_trades: List[Dict[str, Any]]
) -> Dict[str, Any]:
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
