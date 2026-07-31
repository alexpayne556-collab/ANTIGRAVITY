from typing import Dict, Any

# DECLARED PAYOFF SHAPE AT BIRTH
# High hit rate, contractual small steady gains (Bank buyback bid floor)
DECLARED_PAYOFF_SHAPE = {
    "TARGET_HIT_RATE": 0.75,
    "TARGET_PAYOFF_RATIO": 1.2,
    "EXPECTED_GAIN_PER_WIN_PCT": 12.0,
    "EXPECTED_LOSS_PER_MISS_PCT": -8.0
}

def evaluate_asr_program_8k(
    ticker: str,
    filing_text: str,
    market_cap_m: float,
    current_price: float
) -> Dict[str, Any]:
    """
    CONFIRMED MECHANISM STATEMENT:
    Contractual obligation written into SEC Form 8-K. Bank buyback algorithms are legally 
    mandated to purchase shares daily on VWAP over 30-90 trading sessions, creating a firm price floor.
    """
    text_lower = filing_text.lower()
    has_asr_keywords = ("accelerated share repurchase" in text_lower or 
                         "asr agreement" in text_lower or 
                         "share buyback agreement" in text_lower)

    if has_asr_keywords:
        return {
            "TICKER": ticker.upper().strip(),
            "ASR_DETECTED": True,
            "MECHANISM": "BANK_VWAP_BUY_BID_FLOOR",
            "HOLD_STRATEGY": "Branch C (30-Day Multi-Week Upward Drift)",
            "SIGNAL_REASON": "Active ASR 8-K forces daily bank VWAP buying algorithm across 30-90 trading sessions",
            "DECLARED_PAYOFF_SHAPE": DECLARED_PAYOFF_SHAPE
        }

    return {
        "TICKER": ticker.upper().strip(),
        "ASR_DETECTED": False,
        "MECHANISM": "NONE",
        "HOLD_STRATEGY": "BASELINE",
        "SIGNAL_REASON": "No Accelerated Share Repurchase agreement found in filing text",
        "DECLARED_PAYOFF_SHAPE": DECLARED_PAYOFF_SHAPE
    }
