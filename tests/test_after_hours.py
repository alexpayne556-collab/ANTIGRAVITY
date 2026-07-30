import unittest
from engine.after_hours import parse_after_hours_catalyst

class TestAfterHours(unittest.TestCase):
    def test_parse_after_hours_catalyst(self):
        parsed = parse_after_hours_catalyst(
            ticker="mobx",
            filing_type="Defense.gov Award",
            filing_timestamp_et="17:05:00",
            catalyst_headline="DoD Award $15M Counter-Drone Contract",
            current_after_hours_price=1.50,
            atr_14=0.15
        )
        self.assertEqual(parsed["TICKER"], "MOBX")
        self.assertEqual(parsed["AFTER_HOURS_PRICE"], 1.50)
        self.assertEqual(parsed["AH_ENTRY_ZONE_LOWER"], 1.44) # 1.50 - (0.4 * 0.15)
        self.assertEqual(parsed["AH_ENTRY_ZONE_UPPER"], 1.65) # 1.50 + (1.0 * 0.15)
        self.assertEqual(parsed["AH_TRIGGER_STATUS"], "ACTIVE_PREMARKET_WATCH")

if __name__ == "__main__":
    unittest.main()
