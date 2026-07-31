def evaluate_five_dollar_mandate_lift(
    previous_price: float,
    current_price: float,
    filing_verified: bool
) -> dict:
    """
    Detects stocks crossing back above $5.00 on verified primary catalysts.
    Grounded in SEC Rule 3a51-1 & Falkenstein (1996) mutual fund mandate research.
    """
    crossed_above_five = previous_price < 5.00 and current_price >= 5.00
    mandate_lift_triggered = crossed_above_five and filing_verified
    return {
        'previous_price': previous_price,
        'current_price': current_price,
        'crossed_above_five': crossed_above_five,
        'mandate_lift_triggered': mandate_lift_triggered,
        'signal_status': 'MANDATE_EXCLUSION_LIFT_ACTIVE' if mandate_lift_triggered else 'BASELINE'
    }
