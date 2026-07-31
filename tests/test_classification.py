import unittest
from engine.classification import (
    classify_candidate,
    format_unclassified_anomaly_row,
    evaluate_candidate_class_promotion
)

class TestClassification(unittest.TestCase):
    def test_classify_candidate_unclassified(self):
        result = classify_candidate("UNCLASSIFIED")
        self.assertEqual(result["PATTERN_CODE"], "UNCLASSIFIED")
        self.assertEqual(result["PATTERN_NAME"], "Unclassified Anomaly")

    def test_format_unclassified_anomaly_row(self):
        row = format_unclassified_anomaly_row(
            ticker="UNKNOWN_MOVE",
            price_move_pct=35.0,
            market_cap_m=45.0,
            public_float_m=8.0,
            precondition_screenable_terms="Float < 10M AND Market Cap $20M-$50M",
            primary_trigger_document_url="https://www.sec.gov/edgar",
            why_fits_no_existing_class="Moved on customer expansion announcement with no SEC filing, no insider Form 4, no dilution event, and no sector move"
        )
        self.assertEqual(row["TICKER"], "UNKNOWN_MOVE")
        self.assertEqual(row["PATTERN_CODE"], "UNCLASSIFIED")
        self.assertIn("no dilution event", row["WHY_FITS_NO_EXISTING_CLASS"])

    def test_evaluate_candidate_class_promotion_success(self):
        rows = [{"TICKER": "A"}, {"TICKER": "B"}, {"TICKER": "C"}]
        res = evaluate_candidate_class_promotion(
            unclassified_rows=rows,
            active_testing_class_count=7, # 7 active < 8 cap -> slot available
            proposed_screener_query="Market Cap < $50M AND Rel Vol > 4x",
            falsifier_hypothesis="Price drops > 5% on Day T+1"
        )
        self.assertEqual(res["PROMOTION_STATUS"], "PROMOTED_TO_ACTIVE_TESTING")

    def test_evaluate_candidate_class_promotion_queued_cap(self):
        rows = [{"TICKER": "A"}, {"TICKER": "B"}, {"TICKER": "C"}]
        res = evaluate_candidate_class_promotion(
            unclassified_rows=rows,
            active_testing_class_count=8, # Cap reached (8 active)
            proposed_screener_query="Market Cap < $50M AND Rel Vol > 4x",
            falsifier_hypothesis="Price drops > 5% on Day T+1"
        )
        self.assertEqual(res["PROMOTION_STATUS"], "QUEUED_NO_TESTING_SLOT")
        self.assertIn("testing slots capped at 8", res["REASON"])

if __name__ == "__main__":
    unittest.main()
