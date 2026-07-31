import unittest
from engine.backtest import (
    simulate_trade_outcomes,
    split_ledger_in_sample_out_of_sample,
    calculate_t_statistic,
    evaluate_variant_holdout_validation
)

class TestBacktest(unittest.TestCase):
    def test_split_ledger_in_sample_out_of_sample(self):
        rows = [{"id": i} for i in range(100)]
        in_sample, oos = split_ledger_in_sample_out_of_sample(rows, in_sample_ratio=0.70)
        self.assertEqual(len(in_sample), 70)
        self.assertEqual(len(oos), 30)

    def test_calculate_t_statistic(self):
        # 70% win rate on 100 trades -> t-stat = (0.70 - 0.50) / sqrt(0.25/100) = 0.20 / 0.05 = 4.0
        t_stat = calculate_t_statistic(0.70, 100)
        self.assertEqual(t_stat, 4.0)

    def test_evaluate_variant_holdout_validation(self):
        in_sample = [{"return_pct": 10.0}] * 70
        oos_winning = [{"return_pct": 10.0}] * 30 # 100% win rate on 30 trades -> t-stat > 3.0
        
        res = evaluate_variant_holdout_validation(in_sample, oos_winning, t_stat_threshold=3.0)
        self.assertTrue(res["PASSED_HOLDOUT_VALIDATION"])
        self.assertEqual(res["VALIDATION_STATUS"], "PASSED_HOLDOUT_GRADUATED")

if __name__ == "__main__":
    unittest.main()
