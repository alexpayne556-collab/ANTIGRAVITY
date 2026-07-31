from typing import Dict, Any

# DECLARED PAYOFF SHAPE AT BIRTH
# Low hit rate, fat-tailed large payoffs (Micro-cap warrant leverage)
DECLARED_PAYOFF_SHAPE = {
    "TARGET_HIT_RATE": 0.35,
    "TARGET_PAYOFF_RATIO": 3.5,
    "EXPECTED_GAIN_PER_WIN_PCT": 35.0,
    "EXPECTED_LOSS_PER_MISS_PCT": -10.0
}

def evaluate_warrant_leverage_squeeze(
    ticker: str,
    is_warrant_symbol: bool,
    current_price: float,
    volume_multiplier_vs_20d: float,
    public_float_m: float
) -> Dict[str, Any]:
    """
    REFACTORED MECHANISM STATEMENT:
    Fixed mechanism claim: Warrants are NOT options (no market-maker dealer delta hedging).
    Correct mechanism: Pure financial LEVERAGE on a low float micro-cap. 
    Warrants represent high-beta upside exposure with a fixed strike. When relative volume 
    surges > 5.0x on public float < 10M shares, low-float buying forces explosive leverage moves.
    """
    is_low_float_warrant = is_warrant_symbol and (public_float_m < 10.0 or current_price < 2.00)
    is_volume_burst = volume_multiplier_vs_20d >= 5.0

    if is_low_float_warrant and is_volume_burst:
        return {
            "TICKER": ticker.upper().strip(),
            "WARRANT_SQUEEZE_DETECTED": True,
            "MECHANISM": "MICRO_FLOAT_WARRANT_LEVERAGE",
            "HOLD_STRATEGY": "Branch A (1-Day Next-Morning Momentum Exit)",
            "SIGNAL_REASON": f"High-beta warrant leverage surge ({volume_multiplier_vs_20d:.1f}x ADV) on float {public_float_m:.1f}M shares",
            "DECLARED_PAYOFF_SHAPE": DECLARED_PAYOFF_SHAPE
        }

    return {
        "TICKER": ticker.upper().strip(),
        "WARRANT_SQUEEZE_DETECTED": False,
        "MECHANISM": "NONE",
        "HOLD_STRATEGY": "BASELINE",
        "SIGNAL_REASON": "Warrant leverage criteria not met",
        "DECLARED_PAYOFF_SHAPE": DECLARED_PAYOFF_SHAPE
    }
