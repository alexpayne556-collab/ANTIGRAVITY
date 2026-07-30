import unittest
from engine.anti_gravity import BiologicalCellConsensus

class TestAntiGravity(unittest.TestCase):
    def test_evaluate_candidate_cells_pass(self):
        valid_candidate = {
            "TICKER": "RXT",
            "CASH_RUNWAY_QUARTERS": 5.0,
            "has_active_s3_atm": True,
            "FILING_STATUS": "VERIFIED_PRIMARY_SOURCE",
            "EVENT": "Backlog Turnaround",
            "MECHANISM": "Sustained Re-rating",
            "VIX_INDEX": 14.5
        }
        passed, consensus = BiologicalCellConsensus.evaluate_candidate_cells(valid_candidate)
        self.assertTrue(passed)
        self.assertEqual(consensus["TICKER"], "RXT")
        self.assertEqual(consensus["ACTIVE_CELLS_COUNT"], 4)
        self.assertTrue(consensus["CONSENSUS_PASSED"])

    def test_evaluate_candidate_cells_fail_dilution(self):
        dilutive_candidate = {
            "TICKER": "DILUTE",
            "CASH_RUNWAY_QUARTERS": 0.8,
            "has_active_s3_atm": True,
            "FILING_STATUS": "VERIFIED_PRIMARY_SOURCE",
            "VIX_INDEX": 15.0
        }
        passed, consensus = BiologicalCellConsensus.evaluate_candidate_cells(dilutive_candidate)
        self.assertFalse(passed)
        self.assertFalse(consensus["CONSENSUS_PASSED"])

if __name__ == "__main__":
    unittest.main()
