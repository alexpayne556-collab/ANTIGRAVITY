import unittest
from engine.calibration import (
    calculate_rolling_30d_win_rate,
    recalibrate_pattern_weights,
    apply_macro_regime_switch
)

class TestCalibration(unittest.TestCase):
    def test_calculate_rolling_30d_win_rate(self):
        outcomes = ["HIT", "HIT", "HIT", "MISS", "FALSIFIER_TRIGGERED"]
        self.assertEqual(calculate_rolling_30d_win_rate(outcomes), 0.60)

    def test_apply_macro_regime_switch(self):
        candidate = {"TICKER": "EOSE", "HOLD_HORIZON": "Branch B", "HOLD_DESCRIPTION": "1-Week Swing"}
        
        # High volatility VIX = 28.0 -> Shifts to Branch A defensive
        high_vol = apply_macro_regime_switch(28.0, candidate)
        self.assertEqual(high_vol["HOLD_HORIZON"], "Branch A")
        self.assertIn("HIGH_VOLATILITY", high_vol["MACRO_REGIME"])
        
        # Low volatility VIX = 12.0 -> Expands to Branch C
        low_vol = apply_macro_regime_switch(12.0, candidate)
        self.assertEqual(low_vol["HOLD_HORIZON"], "Branch C")
        self.assertIn("LOW_VOLATILITY", low_vol["MACRO_REGIME"])

    def test_recalibrate_pattern_weights(self):
        performance = {
            "P2": ["HIT", "HIT", "HIT", "MISS"],
            "P3": ["HIT", "MISS", "MISS", "MISS"],
            "P11": ["HIT", "HIT", "MISS", "MISS"]
        }
        weights = recalibrate_pattern_weights(performance)
        self.assertEqual(weights["P2"]["STATUS"], "ELEVATED")
        self.assertEqual(weights["P3"]["STATUS"], "DE_WEIGHTED")
        self.assertEqual(weights["P11"]["STATUS"], "BASELINE")

if __name__ == "__main__":
    unittest.main()
