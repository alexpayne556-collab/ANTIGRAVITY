import unittest
import os
from engine.darwin_evolver import DarwinianMarketEvolver

class TestDarwinEvolver(unittest.TestCase):
    def test_calculate_birth_fitness_and_gap(self):
        prior_fitness = DarwinianMarketEvolver.calculate_birth_fitness(1.0, 6.5)
        self.assertEqual(prior_fitness, 1.65)

        # AXTI 28-day gap (July 2 to July 30)
        gap_days = DarwinianMarketEvolver.calculate_disclosure_recognition_gap("2026-07-02", "2026-07-30")
        self.assertEqual(gap_days, 28)

    def test_evaluate_hypothesis_birth_fitness_pass(self):
        fit_hyp = {
            "TICKER": "AXTI",
            "SOURCE_CREDIBILITY_SCORE": 1.0,
            "CASH_RUNWAY_QUARTERS": 6.5,
            "HAS_ACTIVE_S3_ATM": False,
            "HAS_PRIMARY_FILING": True
        }
        survived, reason, evaluated = DarwinianMarketEvolver.evaluate_hypothesis_birth_fitness(fit_hyp)
        self.assertTrue(survived)
        self.assertEqual(evaluated["SELECTION_STATUS"], "BIRTH_PASSED")
        self.assertEqual(evaluated["BIRTH_FITNESS"], 1.65)

    def test_log_module_death_with_inheritance(self):
        base_dir = "/working_dir/c_dc654a0cd942cbf6"
        killed_path = DarwinianMarketEvolver.log_module_death_with_inheritance(
            base_dir,
            "HIGH_TURNOVER_DILUTION_PUMP",
            "Realized expectancy <= 0% due to daily float turnover > 1.0x",
            "exclude_float_turnover_above_1_0x",
            35,
            -4.5
        )
        self.assertTrue(os.path.exists(killed_path))

if __name__ == "__main__":
    unittest.main()
