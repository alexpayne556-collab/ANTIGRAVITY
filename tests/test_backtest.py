import unittest
from engine.backtest import simulate_trade_outcomes

class TestBacktest(unittest.TestCase):
    def test_simulate_trade_outcomes(self):
        trades = [
            {"return_pct": 25.0},
            {"return_pct": 15.0},
            {"return_pct": -5.0},
            {"return_pct": 30.0}
        ]
        res = simulate_trade_outcomes(trades)
        self.assertEqual(res["total_trades"], 4)
        self.assertEqual(res["wins"], 3)
        self.assertEqual(res["losses"], 1)
        self.assertEqual(res["win_rate_pct"], 75.0)
        self.assertEqual(res["avg_return_pct"], 16.25)
        self.assertEqual(res["profit_factor"], 14.0)

if __name__ == "__main__":
    unittest.main()
