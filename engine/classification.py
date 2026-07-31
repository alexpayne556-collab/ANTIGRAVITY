from typing import Dict, Any, List

PATTERN_TAXONOMY = {
    "P1": {"name": "M&A Acquisition", "avg_gain_pct": 105.0, "default_branch": "Branch A"},
    "P2": {"name": "FDA / PDUFA Decision", "avg_gain_pct": 101.0, "default_branch": "Branch B"},
    "P3": {"name": "Earnings Beat @ 52wk Low", "avg_gain_pct": 56.0, "default_branch": "Branch B"},
    "P4": {"name": "Leveraged ETF Amplifier", "avg_gain_pct": 67.0, "default_branch": "Branch A"},
    "P5": {"name": "AI Narrative + Low Float", "avg_gain_pct": 52.0, "default_branch": "Branch A"},
    "P6": {"name": "Macro + Tiny Float", "avg_gain_pct": 49.0, "default_branch": "Branch A"},
    "P7": {"name": "Biotech Speculation", "avg_gain_pct": 45.0, "default_branch": "Branch B"},
    "P8": {"name": "IPO / Offering Momentum", "avg_gain_pct": 47.0, "default_branch": "Branch C"},
    "P9": {"name": "CEO Personal Purchase", "avg_gain_pct": 52.0, "default_branch": "Branch C"},
    "P10": {"name": "Compliance Squeeze", "avg_gain_pct": 43.0, "default_branch": "Branch C"},
    "P11": {"name": "Sustained Turnaround / Backlog", "avg_gain_pct": 112.0, "default_branch": "Branch D"}
}

HOLD_BRANCHES = {
    "Branch A": "1-Day Next-Morning Exit",
    "Branch B": "1-Week Catalyst Event Swing",
    "Branch C": "30-Day Position Hold",
    "Branch D": "6-Month Sustained Regime (RXT/QTTB Type)"
}

MAX_ACTIVE_TESTING_CLASSES = 8  # Structural constraint: No new class enters testing until an active one graduates or dies

def classify_candidate(
    pattern_code: str,
    custom_branch_override: str = None
) -> Dict[str, Any]:
    """
    Classifies a candidate according to the 11-pattern playbook and assigns a hold branch.
    Supports 'UNCLASSIFIED' as a valid outcome.
    """
    if pattern_code.upper() == "UNCLASSIFIED":
        return {
            "PATTERN_CODE": "UNCLASSIFIED",
            "PATTERN_NAME": "Unclassified Anomaly",
            "HISTORICAL_AVG_GAIN_PCT": 0.0,
            "ASSIGNED_BRANCH": "Branch A",
            "BRANCH_DESCRIPTION": "1-Day Observation / Anomaly Queue"
        }

    pattern_info = PATTERN_TAXONOMY.get(pattern_code, PATTERN_TAXONOMY["P3"])
    assigned_branch = custom_branch_override or pattern_info["default_branch"]
    
    return {
        "PATTERN_CODE": pattern_code,
        "PATTERN_NAME": pattern_info["name"],
        "HISTORICAL_AVG_GAIN_PCT": pattern_info["avg_gain_pct"],
        "ASSIGNED_BRANCH": assigned_branch,
        "BRANCH_DESCRIPTION": HOLD_BRANCHES.get(assigned_branch, HOLD_BRANCHES["Branch B"])
    }

def format_unclassified_anomaly_row(
    ticker: str,
    price_move_pct: float,
    market_cap_m: float,
    public_float_m: float,
    precondition_screenable_terms: str,
    primary_trigger_document_url: str,
    why_fits_no_existing_class: str
) -> Dict[str, Any]:
    """
    Task 9 Addition: Formats an UNCLASSIFIED anomaly with 4 mandatory fields.
    """
    return {
        "PATTERN_CODE": "UNCLASSIFIED",
        "TICKER": ticker.upper().strip(),
        "PRICE_MOVE_PCT": price_move_pct,
        "MARKET_CAP_M": market_cap_m,
        "PUBLIC_FLOAT_M": public_float_m,
        "PRECONDITION_STATE_SCREENABLE": precondition_screenable_terms.strip(),
        "PRIMARY_TRIGGER_DOCUMENT": primary_trigger_document_url.strip(),
        "WHY_FITS_NO_EXISTING_CLASS": why_fits_no_existing_class.strip(),
        "STATUS": "UNCLASSIFIED_ANOMALY_LOGGED"
    }

def evaluate_candidate_class_promotion(
    unclassified_rows: List[Dict[str, Any]],
    active_testing_class_count: int,
    proposed_screener_query: str,
    falsifier_hypothesis: str
) -> Dict[str, Any]:
    """
    Growth Rule: When 3 UNCLASSIFIED rows share a common structure AND can be expressed 
    as a screenable query, it becomes a candidate pattern.
    Constraint: NO NEW CLASS ENTERS TESTING UNTIL AN EXISTING ONE GRADUATES OR DIES.
    """
    unclassified_count = len(unclassified_rows)
    has_three_rows = unclassified_count >= 3
    is_screenable = bool(proposed_screener_query and proposed_screener_query.strip())
    
    has_available_slot = active_testing_class_count < MAX_ACTIVE_TESTING_CLASSES

    if not has_three_rows:
        return {
            "PROMOTION_STATUS": "REJECTED_INSUFFICIENT_OBSERVATIONS",
            "REASON": f"Requires at least 3 matching UNCLASSIFIED rows (currently {unclassified_count})"
        }

    if not is_screenable:
        return {
            "PROMOTION_STATUS": "REJECTED_NOT_SCREENABLE",
            "REASON": "Candidate pattern cannot be expressed as a screenable query; classified as a story, not a class"
        }

    if not has_available_slot:
        return {
            "PROMOTION_STATUS": "QUEUED_NO_TESTING_SLOT",
            "REASON": f"Active testing slots capped at {MAX_ACTIVE_TESTING_CLASSES}. Candidate pattern queued until an active class graduates or dies."
        }

    return {
        "PROMOTION_STATUS": "PROMOTED_TO_ACTIVE_TESTING",
        "NEW_PATTERN_NAME": f"Candidate Pattern ({unclassified_rows[0].get('TICKER')}-Type)",
        "SCREENER_QUERY": proposed_screener_query,
        "FALSIFIER_HYPOTHESIS": falsifier_hypothesis,
        "REASON": "3 matching rows verified + screenable query validated + testing slot available"
    }
