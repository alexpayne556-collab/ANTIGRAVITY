import unittest
from engine.entry_zones import (
    calculate_volatility_entry_zone,
    evaluate_catalyst_confirmation_trigger,
    evaluate_momentum_breakout_trigger
)

class TestEntryZones(unittest.TestCase):
    def test_calculate_volatility_entry_zone(self):
        res = calculate_volatility_entry_zone(5.50, 0.50, 6.00)
        self.assertEqual(res["entry_zone_lower"], 5.25)
        self.assertEqual(res["entry_zone_upper"], 6.10)
        self.assertTrue(res["in_entry_zone"])
        self.assertEqual(res["zone_formatted"], "$5.25 - $6.10")

    def test_evaluate_catalyst_confirmation_trigger_confirmed(self):
        confirmed, reason = evaluate_catalyst_confirmation_trigger(
            in_entry_zone=True,
            filing_verified=True,
            volume_multiplier_vs_20d=2.5,
            above_vwap=True
        )
        self.assertTrue(confirmed)
        self.assertIn("ENTRY CONFIRMED", reason)

    def test_evaluate_momentum_breakout_trigger_chase_confirmed(self):
        # Straight-line breakout: price $10.00 (52wk high $10.00), volume 4.5x, float turnover 22%
        # No pullback into entry zone occurred, but momentum breakout entry fires immediately!
        confirmed, reason, details = evaluate_momentum_breakout_trigger(
            filing_verified=True,
            volume_multiplier_vs_20d=4.5,
            current_price=10.00,
            previous_52wk_high=10.00,
            above_vwap=True,
            float_turnover_pct=22.0
        )
        self.assertTrue(confirmed)
        self.assertIn("MOMENTUM BREAKOUT ENTRY CONFIRMED", reason)
        self.assertEqual(details["entry_type"], "MOMENTUM_BREAKOUT_CHASE")
        self.assertEqual(details["suggested_falsifier_stop"], 9.30) # 7% trailing stop

    def test_evaluate_momentum_breakout_trigger_unbacked(self):
        confirmed, reason, details = evaluate_momentum_breakout_trigger(
            filing_verified=False, # Unbacked pump
            volume_multiplier_vs_20d=5.0,
            current_price=10.00,
            previous_52wk_high=10.00,
            above_vwap=True,
            float_turnover_pct=20.0
        )
        self.assertFalse(confirmed)
        self.assertIn("Unbacked momentum surge", reason)

if __name__ == "__main__":
    unittest.main()
