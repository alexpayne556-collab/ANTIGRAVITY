import unittest
from engine.classification import classify_candidate

class TestClassification(unittest.TestCase):
    def test_classify_candidate_p2_default(self):
        result = classify_candidate("P2")
        self.assertEqual(result["PATTERN_CODE"], "P2")
        self.assertEqual(result["PATTERN_NAME"], "FDA / PDUFA Decision")
        self.assertEqual(result["ASSIGNED_BRANCH"], "Branch B")
        self.assertIn("Catalyst Event Swing", result["BRANCH_DESCRIPTION"])

    def test_classify_candidate_p11_sustained_regime(self):
        result = classify_candidate("P11")
        self.assertEqual(result["PATTERN_CODE"], "P11")
        self.assertEqual(result["PATTERN_NAME"], "Sustained Turnaround / Backlog")
        self.assertEqual(result["ASSIGNED_BRANCH"], "Branch D")
        self.assertIn("6-Month Sustained Regime", result["BRANCH_DESCRIPTION"])

    def test_classify_candidate_override(self):
        result = classify_candidate("P3", custom_branch_override="Branch D")
        self.assertEqual(result["PATTERN_CODE"], "P3")
        self.assertEqual(result["ASSIGNED_BRANCH"], "Branch D")

if __name__ == "__main__":
    unittest.main()
