import unittest
from engine.dashboard import format_executive_briefing_card, generate_master_dashboard_payload

class TestDashboard(unittest.TestCase):
    def test_format_executive_briefing_card(self):
        candidate = {
            "TICKER": "EOSE",
            "CURRENT_PRICE_VERIFIED": "3.14",
            "PRICE_FETCHED_AT_UTC": "2026-07-30T17:00:00Z",
            "PRICE_SOURCE": "ROBINHOOD_MCP_LIVE",
            "EVENT": "Data Center Storage Bottleneck",
            "MECHANISM": "Grid Interconnection Delays",
            "HOLD_DESCRIPTION": "1-Week Catalyst Event Swing",
            "EXPECTED_BAND": "$3.14 - $4.50",
            "FALSIFIER": "$2.85",
            "SOURCE_URL": "https://www.sec.gov/edgar",
            "MACRO_REGIME": "NEUTRAL_REGIME"
        }
        card = format_executive_briefing_card(candidate)
        self.assertIn("EOSE", card)
        self.assertIn("3.14", card)

    def test_generate_master_dashboard_payload(self):
        propositions = [{
            "TICKER": "EOSE",
            "CURRENT_PRICE_VERIFIED": "3.14",
            "PRICE_FETCHED_AT_UTC": "2026-07-30T17:00:00Z",
            "PRICE_SOURCE": "ROBINHOOD_MCP_LIVE"
        }]
        theses = [{"TICKER": "MOD", "TREND": "Liquid Cooling"}]
        weights = {"P2": 1.5, "P3": 1.0}
        health = {"STATUS": "HEALTHY_ALL_RUNS_COMPLETE"}

        payload = generate_master_dashboard_payload(propositions, theses, weights, health)
        self.assertEqual(payload["DASHBOARD_VERSION"], "2.0.0")
        self.assertEqual(payload["ACTIVE_PROPOSITIONS_COUNT"], 1)
        self.assertEqual(payload["FORESIGHT_THESES_COUNT"], 1)
        self.assertEqual(payload["HEALTH_STATUS"]["STATUS"], "HEALTHY_ALL_RUNS_COMPLETE")

if __name__ == "__main__":
    unittest.main()
