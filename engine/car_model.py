def calculate_cumulative_abnormal_return(
    stock_return_pct: float,
    sector_etf_return_pct: float
) -> dict:
    """
    Calculates Sector-Adjusted Cumulative Abnormal Return (CAR).
    Grounded in MacKinlay (1997) event study methodology.
    """
    abnormal_return = round(stock_return_pct - sector_etf_return_pct, 2)
    is_true_alpha = abnormal_return >= 5.0  # Beat sector by >= 5%
    return {
        'stock_return_pct': stock_return_pct,
        'sector_etf_return_pct': sector_etf_return_pct,
        'abnormal_return_car': abnormal_return,
        'is_true_alpha_mechanism': is_true_alpha,
        'classification': 'MECHANISM_ALPHA' if is_true_alpha else 'BETA_WEARING_A_THESIS'
    }
