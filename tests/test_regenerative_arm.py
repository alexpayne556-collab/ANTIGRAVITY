import unittest
import os
from engine.regenerative_arm import RegenerativeArmGenerator

class TestRegenerativeArm(unittest.TestCase):
    def test_detect_system_capability_gaps(self):
        gaps = RegenerativeArmGenerator.detect_system_capability_gaps([])
        self.assertEqual(len(gaps), 2)
        gap_types = [g["GAP_TYPE"] for g in gaps]
        self.assertIn("CAR_ABNORMAL_RETURN", gap_types)
        self.assertIn("MANDATE_PRICE_FLOOR_LIFT", gap_types)

    def test_generate_car_and_mandate_modules(self):
        base_dir = "/working_dir/c_dc654a0cd942cbf6"
        car_file = RegenerativeArmGenerator.generate_car_model_module(base_dir)
        lift_file = RegenerativeArmGenerator.generate_mandate_lift_module(base_dir)
        
        self.assertTrue(os.path.exists(car_file))
        self.assertTrue(os.path.exists(lift_file))

        # Import dynamically and test
        from engine.car_model import calculate_cumulative_abnormal_return
        from engine.mandate_lift import evaluate_five_dollar_mandate_lift

        car_res = calculate_cumulative_abnormal_return(25.7, 12.0)
        self.assertEqual(car_res["abnormal_return_car"], 13.7)
        self.assertTrue(car_res["is_true_alpha_mechanism"])

        lift_res = evaluate_five_dollar_mandate_lift(4.80, 5.25, True)
        self.assertTrue(lift_res["mandate_lift_triggered"])

if __name__ == "__main__":
    unittest.main()
