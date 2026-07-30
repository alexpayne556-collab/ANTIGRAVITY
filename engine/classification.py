from typing import Dict, Any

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

def classify_candidate(
    pattern_code: str,
    custom_branch_override: str = None
) -> Dict[str, Any]:
    """
    Classifies a candidate according to the 11-pattern playbook and assigns a hold branch.
    """
    pattern_info = PATTERN_TAXONOMY.get(pattern_code, PATTERN_TAXONOMY["P3"])
    assigned_branch = custom_branch_override or pattern_info["default_branch"]
    
    return {
        "PATTERN_CODE": pattern_code,
        "PATTERN_NAME": pattern_info["name"],
        "HISTORICAL_AVG_GAIN_PCT": pattern_info["avg_gain_pct"],
        "ASSIGNED_BRANCH": assigned_branch,
        "BRANCH_DESCRIPTION": HOLD_BRANCHES.get(assigned_branch, HOLD_BRANCHES["Branch B"])
    }
