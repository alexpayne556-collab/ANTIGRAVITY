import unittest
import os
from engine.state_report import generate_deterministic_state_report

class TestStateReport(unittest.TestCase):
    def test_generate_deterministic_state_report(self):
        base_dir = "/working_dir/c_dc654a0cd942cbf6"
        report = generate_deterministic_state_report(base_dir)
        
        self.assertEqual(report["DETERMINISTIC_INSPECTION_STATUS"], "SUCCESS")
        self.assertIn("total_module_files", report["FILESYSTEM_MODULES"])
        self.assertGreaterEqual(report["FILESYSTEM_MODULES"]["total_module_files"], 15)
        self.assertGreaterEqual(report["TEST_SUITE_EXECUTION"]["total_test_cases_on_disk"], 30)
        self.assertTrue(os.path.exists(os.path.join(base_dir, "STATE.json")))
        self.assertTrue(os.path.exists(os.path.join(base_dir, "STATE.md")))

if __name__ == "__main__":
    unittest.main()
