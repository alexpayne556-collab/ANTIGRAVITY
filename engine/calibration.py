from typing import List, Dict, Any

def calculate_rolling_30d_win_rate(outcomes: List[str]) -> float:
    """
    Calculates win rate over outcomes ('HIT', 'MISS', 'FALSIFIER_TRIGGERED').
    """
    valid_outcomes = [o.upper() for o in outcomes if o.upper() in ["HIT", "MISS", "FALSIFIER_TRIGGERED"]]
    if not valid_outcomes:
        return 0.50  # Default baseline
    hits = sum(1 for o in valid_outcomes if o == "HIT")
    return hits / len(valid_outcomes)

def apply_macro_regime_switch(vix_index: float, candidate: Dict[str, Any]) -> Dict[str, Any]:
    """
    Enhancement 3: Macro Regime Switching Filter.
    Dynamically modifies holding horizons and risk parameters based on market volatility:
    - VIX > 25.0: High volatility stress -> Shift to Branch A (1-Day Exit) for defensive profit taking.
    - VIX < 15.0: Low volatility expansion -> Encourage Branch C/D (30-Day or 6-Month Holds).
    - Otherwise: Neutral regime.
    """
    candidate_copy = dict(candidate)
    if vix_index > 25.0:
        candidate_copy["MACRO_REGIME"] = "HIGH_VOLATILITY_DEFENSIVE (VIX > 25)"
        candidate_copy["HOLD_HORIZON"] = "Branch A"
        candidate_copy["HOLD_DESCRIPTION"] = "1-Day Next-Morning Defensive Exit"
    elif vix_index < 15.0:
        candidate_copy["MACRO_REGIME"] = "LOW_VOLATILITY_EXPANSION (VIX < 15)"
        if candidate_copy.get("HOLD_HORIZON") in ["Branch B", "Branch C"]:
            candidate_copy["HOLD_HORIZON"] = "Branch C"
            candidate_copy["HOLD_DESCRIPTION"] = "30-Day Position Hold Expansion"
    else:
        candidate_copy["MACRO_REGIME"] = "NEUTRAL_REGIME (15 <= VIX <= 25)"
    
    return candidate_copy

def recalibrate_pattern_weights(
    pattern_performance_map: Dict[str, List[str]]
) -> Dict[str, Dict[str, Any]]:
    """
    Recalibrates weights based on 30-day win rate thresholds:
    - Win Rate < 40%: De-weight (0.5x weight)
    - Win Rate >= 60%: Elevate (1.5x weight)
    - Otherwise: Baseline (1.0x weight)
    """
    weights = {}
    for pattern_code, outcomes in pattern_performance_map.items():
        win_rate = calculate_rolling_30d_win_rate(outcomes)
        if win_rate < 0.40:
            status = "DE_WEIGHTED"
            weight_multiplier = 0.50
        elif win_rate >= 0.60:
            status = "ELEVATED"
            weight_multiplier = 1.50
        else:
            status = "BASELINE"
            weight_multiplier = 1.00
            
        weights[pattern_code] = {
            "WIN_RATE_30D": round(win_rate, 4),
            "STATUS": status,
            "WEIGHT_MULTIPLIER": weight_multiplier
        }
    return weights
