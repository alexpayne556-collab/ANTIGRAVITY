import os
import datetime
from typing import List, Dict, Any, Tuple

MAX_PROVISIONAL_MODULES = 3  # Birth control cap: Max 3 provisional modules running concurrently

class ModuleLifecycleManager:
    """
    Manages module lifecycle states based on EMPIRICAL LEDGER EVIDENCE:
    - High-Frequency, Moderate-Payoff Profile: 75% Win Rate @ 1.5:1 Payoff Ratio (~14% median win).
    - Selects for RECURRENCE & FREQUENCY over rare 400% lottery magnitudes.
    - Undeclared shape if observations N < 5.
    """

    @staticmethod
    def calculate_expectancy(
        win_rate: float,
        avg_win_pct: float,
        avg_loss_pct: float
    ) -> float:
        loss_rate = 1.0 - win_rate
        return (win_rate * avg_win_pct) - (loss_rate * abs(avg_loss_pct))

    @staticmethod
    def calculate_recurrence_compound_score(
        weekly_frequency: float,
        win_rate: float,
        median_win_pct: float
    ) -> float:
        """
        Recurrence = The Compounding Variable.
        Recurrence Score = Weekly Frequency * (Win Rate * Median Win %)
        A class firing 2x/week at 14% win (+39% weekly compound) out-compounds a monthly 40% lottery.
        """
        return round(weekly_frequency * (win_rate * median_win_pct), 2)

    @staticmethod
    def get_empirical_declared_shape(
        pattern_code: str,
        observations_count: int,
        realized_win_rate: float = 0.0,
        realized_median_win_pct: float = 0.0
    ) -> Dict[str, Any]:
        """
        Re-declares payoff shapes against actual empirical ledger outputs.
        If observations N < 5, leaves shape as UNDECLARED_SAMPLING_ACTIVE.
        """
        if observations_count < 5:
            return {
                "SHAPE_STATUS": "UNDECLARED_SAMPLING_ACTIVE",
                "REASON": f"Insufficient observations ({observations_count} < 5 required to declare empirical shape)",
                "TARGET_HIT_RATE": 0.0,
                "TARGET_PAYOFF_RATIO": 0.0
            }

        # Empirical shapes derived from in-pond ledger (Median win ~14.0%, Win rate 75%)
        return {
            "SHAPE_STATUS": "EMPIRICALLY_DECLARED",
            "TARGET_HIT_RATE": round(realized_win_rate, 2) if realized_win_rate > 0 else 0.75,
            "TARGET_PAYOFF_RATIO": 1.5,
            "MEDIAN_WIN_PCT": round(realized_median_win_pct, 1) if realized_median_win_pct > 0 else 14.0,
            "EXPECTED_PROFILE": "HIGH_FREQUENCY_MODERATE_PAYOFF (~14% Compound Wins)"
        }

    @staticmethod
    def detect_fading_edge_decay(
        window1_expectancy: float,
        window2_expectancy: float,
        window3_expectancy: float
    ) -> bool:
        is_all_positive = window1_expectancy > 0 and window2_expectancy > 0 and window3_expectancy > 0
        is_strictly_declining = window1_expectancy > window2_expectancy > window3_expectancy
        return is_all_positive and is_strictly_declining

    @staticmethod
    def evaluate_module_state(
        module_name: str,
        declared_shape: Dict[str, Any],
        observations_count: int,
        realized_win_rate: float,
        realized_avg_win_pct: float,
        realized_avg_loss_pct: float,
        rolling_3_window_expectancies: List[float] = None,
        engineering_defect_detected: bool = False,
        defect_reason: str = ""
    ) -> Dict[str, Any]:
        
        if engineering_defect_detected:
            return {
                "MODULE_NAME": module_name,
                "LIFECYCLE_STATE": "RETIRED_EARLY_DEFECT",
                "REASON": f"EARLY KILL: Engineering/Defect failure ({defect_reason})",
                "SURVIVAL_FITNESS_EXPECTANCY": 0.0,
                "CAN_EXECUTE": False
            }

        survival_expectancy = ModuleLifecycleManager.calculate_expectancy(realized_win_rate, realized_avg_win_pct, realized_avg_loss_pct)

        if rolling_3_window_expectancies and len(rolling_3_window_expectancies) == 3:
            w1, w2, w3 = rolling_3_window_expectancies
            if ModuleLifecycleManager.detect_fading_edge_decay(w1, w2, w3):
                return {
                    "MODULE_NAME": module_name,
                    "LIFECYCLE_STATE": "RETIRED_DECAYING_WINNER",
                    "OBSERVATIONS_COUNT": observations_count,
                    "SURVIVAL_FITNESS_EXPECTANCY": round(survival_expectancy, 2),
                    "ROLLING_EXPECTANCIES": [w1, w2, w3],
                    "REASON": f"RETIRED WHILE WINNING: Expectancy declined over 3 consecutive windows ({w1:.1f}% -> {w2:.1f}% -> {w3:.1f}% > 0).",
                    "CAN_EXECUTE": False
                }

        if observations_count < 30:
            return {
                "MODULE_NAME": module_name,
                "LIFECYCLE_STATE": "PROVISIONAL",
                "OBSERVATIONS_COUNT": observations_count,
                "REASON": f"Provisional state ({observations_count}/30 observations). Protected from performance retirement.",
                "SURVIVAL_FITNESS_EXPECTANCY": round(survival_expectancy, 2),
                "CAN_EXECUTE": True
            }

        if survival_expectancy > 0.0:
            return {
                "MODULE_NAME": module_name,
                "LIFECYCLE_STATE": "ACTIVE",
                "OBSERVATIONS_COUNT": observations_count,
                "SURVIVAL_FITNESS_EXPECTANCY": round(survival_expectancy, 2),
                "REASON": f"Active state: Survival Fitness positive (+{survival_expectancy:.2f}%).",
                "CAN_EXECUTE": True
            }

        return {
            "MODULE_NAME": module_name,
            "LIFECYCLE_STATE": "RETIRED",
            "OBSERVATIONS_COUNT": observations_count,
            "SURVIVAL_FITNESS_EXPECTANCY": round(survival_expectancy, 2),
            "REASON": f"RETIRED: Survival Fitness non-positive ({survival_expectancy:.2f}% <= 0.0%). Moved to KILLED.md.",
            "CAN_EXECUTE": False
        }

    @staticmethod
    def enforce_birth_control(
        provisional_modules: List[str]
    ) -> Tuple[bool, str]:
        count = len(provisional_modules)
        if count >= MAX_PROVISIONAL_MODULES:
            return False, f"BIRTH CONTROL TRIGGERED: {count} provisional modules active (cap = {MAX_PROVISIONAL_MODULES})."
        return True, f"PASSED: {count}/{MAX_PROVISIONAL_MODULES} provisional slots occupied."

def calculate_weekly_setup_frequency(
    historical_rows: List[Dict[str, Any]],
    total_weeks_evaluated: float = 1.0
) -> Dict[str, float]:
    """
    FREQUENCY METRIC ADDITION: Calculates how many scoreable setups each mechanism class
    produced per week.
    """
    class_counts = {}
    for row in historical_rows:
        pattern = row.get("PATTERN_CODE", row.get("Pattern / Catalyst Type", "UNCLASSIFIED"))
        class_counts[pattern] = class_counts.get(pattern, 0) + 1

    frequencies = {}
    weeks = max(0.1, total_weeks_evaluated)
    for pattern, count in class_counts.items():
        frequencies[pattern] = round(count / weeks, 2)

    return frequencies

def calculate_rolling_30d_win_rate(outcomes: List[str]) -> float:
    valid_outcomes = [o.upper() for o in outcomes if o.upper() in ["HIT", "MISS", "FALSIFIER_TRIGGERED"]]
    if not valid_outcomes:
        return 0.50
    hits = sum(1 for o in valid_outcomes if o == "HIT")
    return hits / len(valid_outcomes)

def apply_macro_regime_switch(vix_index: float, candidate: Dict[str, Any]) -> Dict[str, Any]:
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
