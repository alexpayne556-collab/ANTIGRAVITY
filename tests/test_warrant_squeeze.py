import unittest
from engine.warrant_squeeze import evaluate_warrant_leverage_squeeze, DECLARED_PAYOFF_SHAPE

class TestWarrantSqueeze(unittest.TestCase):
    def test_evaluate_warrant_leverage_squeeze_detected(self):
        res = evaluate_warrant_leverage_squeeze("FTRA+", True, 0.45, 8.4, 5.0)
        self.assertTrue(res["WARRANT_SQUEEZE_DETECTED"])
        self.assertEqual(res["MECHANISM"], "MICRO_FLOAT_WARRANT_LEVERAGE")
        self.assertEqual(res["DECLARED_PAYOFF_SHAPE"]["TARGET_HIT_RATE"], 0.35)

    def test_evaluate_warrant_leverage_squeeze_not_detected(self):
        res = evaluate_warrant_leverage_squeeze("AAPL", False, 220.0, 2.0, 15000.0)
        self.assertFalse(res["WARRANT_SQUEEZE_DETECTED"])

if __name__ == "__main__":
    unittest.main()
