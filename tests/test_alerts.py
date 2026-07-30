import unittest
from engine.alerts import format_gmail_alert_body

class TestAlerts(unittest.TestCase):
    def test_format_gmail_alert_body(self):
        props = [{
            "TICKER": "EOSE",
            "CURRENT_PRICE_VERIFIED": "3.14",
            "EVENT": "Data Center Storage Bottleneck",
            "HOLD_DESCRIPTION": "30-Day Position Hold Expansion",
            "EXPECTED_BAND": "$3.14 - $4.50",
            "FALSIFIER": "$2.85",
            "SOURCE_URL": "https://www.sec.gov/edgar"
        }]
        body = format_gmail_alert_body(props)
        self.assertIn("EOSE", body)
        self.assertIn("$3.14", body)
        self.assertIn("Data Center Storage Bottleneck", body)

if __name__ == "__main__":
    unittest.main()
