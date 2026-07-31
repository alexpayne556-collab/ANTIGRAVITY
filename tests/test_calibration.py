import unittest
import os
from engine.calibration import (
    calculate_rolling_30d_win_rate,
    recalibrate_pattern_weights,
    apply_macro_regime_switch,
    ModuleLifecycleManager,
    calculate_weekly_setup_frequency
)

class TestCalibration(unittest.TestCase):
    def test_calculate_expectancy(self):
        exp = ModuleLifecycleManager.calculate_expectancy(0.75, 14.0, -8.0)
        # (0.75 * 14.0) - (0.25 * 8.0) = 10.5 - 2.0 = +8.5% expectancy
        self.assertEqual(exp, 8.5)

    def test_get_empirical_declared_shape_undeclared_if_under_5_obs(self):
        # 3 observations < 5 -> UNDECLARED_SAMPLING_ACTIVE
        shape = ModuleLifecycleManager.get_empirical_declared_shape("P3", 3)
        self.assertEqual(shape["SHAPE_STATUS"], "UNDECLARED_SAMPLING_ACTIVE")
        self.assertIn("Insufficient observations", shape["REASON"])

    def test_get_empirical_declared_shape_empirical_declaration(self):
        # 8 observations -> EMPIRICALLY_DECLARED (75% hit rate, 14% median win)
        shape = ModuleLifecycleManager.get_empirical_declared_shape("P3", 8, realized_win_rate=0.75, realized_median_win_pct=14.0)
        self.assertEqual(shape["SHAPE_STATUS"], "EMPIRICALLY_DECLARED")
        self.assertEqual(shape["TARGET_HIT_RATE"], 0.75)
        self.assertEqual(shape["MEDIAN_WIN_PCT"], 14.0)

    def test_calculate_weekly_setup_frequency(self):
        rows = [
            {"PATTERN_CODE": "P3"},
            {"PATTERN_CODE": "P3"},
            {"PATTERN_CODE": "P6"},
            {"PATTERN_CODE": "P3"}
        ]
        freq = calculate_weekly_setup_frequency(rows, total_weeks_evaluated=1.0)
        self.assertEqual(freq["P3"], 3.0)
        self.assertEqual(freq["P6"], 1.0)

    def test_calculate_recurrence_compound_score(self):
        # 2x/week frequency, 75% hit rate, 14% median win -> 2.0 * (0.75 * 14.0) = 21.0
        score = ModuleLifecycleManager.calculate_recurrence_compound_score(2.0, 0.75, 14.0)
        self.assertEqual(score, 21.0)

    def test_detect_fading_edge_decay(self):
        is_decaying = ModuleLifecycleManager.detect_fading_edge_decay(15.0, 10.0, 4.0)
        self.assertTrue(is_decaying)

    def test_evaluate_module_state_decaying_winner_retired(self):
        shape = {"TARGET_HIT_RATE": 0.75}
        res = ModuleLifecycleManager.evaluate_module_state(
            module_name="FADING_WINNER_MODULE",
            declared_shape=shape,
            observations_count=90,
            realized_win_rate=0.75,
            realized_avg_win_pct=14.0,
            realized_avg_loss_pct=-8.0,
            rolling_3_window_expectancies=[15.0, 10.0, 4.0]
        )
        self.assertEqual(res["LIFECYCLE_STATE"], "RETIRED_DECAYING_WINNER")
        self.assertFalse(res["CAN_EXECUTE"])

if __name__ == "__main__":
    unittest.main()
