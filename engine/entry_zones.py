from typing import Dict, Any, Tuple

def calculate_volatility_entry_zone(
    reference_support_price: float,
    atr_14: float,
    current_price: float
) -> Dict[str, Any]:
    """
    Replaces exact limit prices (e.g., $5.25) with a Volatility-Adjusted Entry Zone.
    Entry Zone Lower Bound = reference_support_price - (0.5 * atr_14)
    Entry Zone Upper Bound = reference_support_price + (1.2 * atr_14)
    """
    zone_lower = round(max(0.01, reference_support_price - (0.5 * atr_14)), 2)
    zone_upper = round(reference_support_price + (1.2 * atr_14), 2)
    
    in_entry_zone = zone_lower <= current_price <= zone_upper
    
    return {
        "reference_support_price": reference_support_price,
        "entry_zone_lower": zone_lower,
        "entry_zone_upper": zone_upper,
        "current_price": current_price,
        "in_entry_zone": in_entry_zone,
        "zone_formatted": f"${zone_lower:.2f} - ${zone_upper:.2f}"
    }

def evaluate_momentum_breakout_trigger(
    filing_verified: bool,
    volume_multiplier_vs_20d: float,
    current_price: float,
    previous_52wk_high: float,
    above_vwap: bool,
    float_turnover_pct: float
) -> Tuple[bool, str, Dict[str, Any]]:
    """
    Solves Straight-Line +40% Surge Problem:
    Handles unexpected breakouts where price NEVER pulls back into a lower entry zone.
    Triggers an immediate 'Momentum Breakout Entry' when:
    1. Verified primary catalyst exists (8-K, FDA, contract award).
    2. Relative volume >= 3.0x AND holding above VWAP.
    3. Price breaks above resistance / 52wk high OR float turnover >= 15%.
    """
    if not filing_verified:
        return False, "NO ENTRY: Unbacked momentum surge without primary disclosure", {}

    is_breakout = (current_price >= previous_52wk_high * 0.98) or (float_turnover_pct >= 15.0)
    is_high_volume = volume_multiplier_vs_20d >= 3.0 and above_vwap

    if is_breakout and is_high_volume:
        # Tight dynamic stop anchored to VWAP / recent support for momentum entries
        suggested_stop = round(current_price * 0.93, 2)
        return True, "MOMENTUM BREAKOUT ENTRY CONFIRMED: Immediate entry on high-volume primary catalyst surge (No pullback required)", {
            "entry_type": "MOMENTUM_BREAKOUT_CHASE",
            "entry_price": current_price,
            "suggested_falsifier_stop": suggested_stop,
            "reason": f"Volume {volume_multiplier_vs_20d:.1f}x 20D ADV, Float Turnover {float_turnover_pct:.1f}%, Holding Above VWAP"
        }

    return False, "NO MOMENTUM BREAKOUT: Waiting for volume multiplier >= 3x or float turnover >= 15%", {}

def evaluate_catalyst_confirmation_trigger(
    in_entry_zone: bool,
    filing_verified: bool,
    volume_multiplier_vs_20d: float,
    above_vwap: bool
) -> Tuple[bool, str]:
    """
    Evaluates whether a trade entry should fire based on zone entry AND confirmation triggers.
    """
    if not filing_verified:
        return False, "NO ENTRY: Unbacked move without primary SEC filing or official news release"

    if in_entry_zone and (volume_multiplier_vs_20d >= 2.0 or above_vwap):
        return True, "ENTRY CONFIRMED: Price inside Volatility Entry Zone with verified catalyst & volume confirmation"

    if above_vwap and filing_verified and volume_multiplier_vs_20d >= 3.0:
        return True, "ENTRY CONFIRMED: High-volume VWAP breakout on verified primary catalyst"

    return False, "NO ENTRY: Waiting for price to enter Volatility Zone or volume confirmation trigger"
