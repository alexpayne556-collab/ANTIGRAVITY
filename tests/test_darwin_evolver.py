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

        # Missing disclosure date -> None (BUG 5 FIX TEST)
        missing_gap = DarwinianMarketEvolver.calculate_disclosure_recognition_gap(None, "2026-07-30")
        self.assertIsNone(missing_gap)

    def test_log_module_death_with_inheritance_test_fixture_isolation(self):
        # BUG 6 FIX TEST: Test fixture writes to test mock, NOT production KILLED.md
        base_dir = "/working_dir/c_dc654a0cd942cbf6"
        killed_path = DarwinianMarketEvolver.log_module_death_with_inheritance(
            base_dir,
            "TEST_FIXTURE_MODULE",
            "Realized expectancy <= 0%",
            "exclude_high_float_turnover",
            35,
            -4.5,
            is_test_fixture=True
        )
        self.assertIn("KILLED_TEST_MOCK.md", killed_path)

if __name__ == "__main__":
    unittest.main()
