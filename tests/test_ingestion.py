import unittest
from engine.ingestion import normalize_raw_item, normalize_foresight_thesis

class TestIngestion(unittest.TestCase):
    def test_normalize_raw_item(self):
        item = normalize_raw_item(
            ticker="rxt",
            event="Backlog Expansion 8-K Filing",
            source_type="SEC 8-K",
            source_url="https://www.sec.gov/Archives/edgar/data/1810770/d8k.htm",
            how_found="SEC EDGAR Sweep",
            social_volume_spike_pct=120.5
        )
        self.assertEqual(item["TICKER"], "RXT")
        self.assertEqual(item["EVENT"], "Backlog Expansion 8-K Filing")
        self.assertEqual(item["SOURCE_TYPE"], "SEC 8-K")
        self.assertIn("LOGGED_AT_UTC", item)
        self.assertEqual(item["SOCIAL_VOLUME_SPIKE_PCT"], 120.5)

    def test_normalize_foresight_thesis(self):
        thesis = normalize_foresight_thesis(
            technology_domain="AI Data Center Cooling",
            emerging_s_curve_trend="100kW GPU Racks Direct-to-Chip Liquid Cooling",
            physical_bottleneck_required="Quick-disconnect liquid valve couplings",
            target_microcap_ticker="mod",
            estimated_lead_time_days=60,
            source_literature_url="https://www.semiconductor-engineering.com/liquid-cooling"
        )
        self.assertEqual(thesis["TARGET_MICROCAP_TICKER"], "MOD")
        self.assertEqual(thesis["TECHNOLOGY_DOMAIN"], "AI Data Center Cooling")
        self.assertEqual(thesis["ESTIMATED_LEAD_TIME_DAYS"], 60)
        self.assertEqual(thesis["STATUS"], "FORWARD_SPECULATIVE_ACTIVE")

if __name__ == "__main__":
    unittest.main()
