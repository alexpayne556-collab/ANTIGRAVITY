import json
from engine.ingestion import normalize_foresight_thesis
from engine.dashboard import generate_master_dashboard_payload

# 1. Sample Active Propositions
propositions = [
    {
        "TICKER": "REPL",
        "CURRENT_PRICE_VERIFIED": "20.15",
        "EVENT": "FDA PDUFA Goal Date (RP1 + nivolumab)",
        "HOLD_DESCRIPTION": "30-Day Position Hold Expansion",
        "EXPECTED_BAND": "$18.50 - $26.00",
        "FALSIFIER": "$21.53 (Trailing Stop Active)",
        "MACRO_REGIME": "LOW_VOLATILITY_EXPANSION (VIX < 15)",
        "SOURCE_URL": "https://ir.replimune.com/news-releases"
    },
    {
        "TICKER": "EOSE",
        "CURRENT_PRICE_VERIFIED": "3.14",
        "EVENT": "Data Center Storage Bottleneck",
        "HOLD_DESCRIPTION": "30-Day Position Hold Expansion",
        "EXPECTED_BAND": "$3.14 - $4.50",
        "FALSIFIER": "$2.85 (Initial Stop)",
        "MACRO_REGIME": "LOW_VOLATILITY_EXPANSION (VIX < 15)",
        "SOURCE_URL": "https://www.sec.gov/edgar"
    }
]

# 2. Independent Foresight Theses
theses = [
    normalize_foresight_thesis(
        technology_domain="AI Data Center Cooling",
        emerging_s_curve_trend="100kW GPU Racks Direct-to-Chip Liquid Cooling",
        physical_bottleneck_required="Quick-disconnect liquid valve couplings & manifold distribution",
        target_microcap_ticker="MOD",
        estimated_lead_time_days=60,
        source_literature_url="https://www.semiconductor-engineering.com/liquid-cooling-bottleneck"
    ),
    normalize_foresight_thesis(
        technology_domain="Space-Based Compute & Orbital Networks",
        emerging_s_curve_trend="Low-Earth Orbit AI Optical Laser Interconnects",
        physical_bottleneck_required="Radiation-hardened high-speed optical transceivers",
        target_microcap_ticker="CRDO",
        estimated_lead_time_days=90,
        source_literature_url="https://www.eetimes.com/radiation-hardened-optical-transceivers"
    )
]

# 3. Calibration Weights
calibration_weights = {
    "P2_FDA_PDUFA": {"WIN_RATE_30D": 0.75, "STATUS": "ELEVATED", "WEIGHT_MULTIPLIER": 1.5},
    "P3_EARNINGS_LOW": {"WIN_RATE_30D": 0.62, "STATUS": "ELEVATED", "WEIGHT_MULTIPLIER": 1.5},
    "P11_SUSTAINED_REGIME": {"WIN_RATE_30D": 0.50, "STATUS": "BASELINE", "WEIGHT_MULTIPLIER": 1.0}
}

# 4. System Health Status
health_status = {
    "PIPELINE_STATUS": "HEALTHY",
    "SCHEDULED_TASKS_ACTIVE": 8,
    "HEALTH_AUDITS_LAST_24H": 3,
    "AUTO_REPAIRS_EXECUTED": 0,
    "LAST_AUDIT_TIMESTAMP_UTC": "2026-07-30T17:00:00Z"
}

# Generate Dashboard Payload
payload = generate_master_dashboard_payload(propositions, theses, calibration_weights, health_status)

print("=== UNIFIED FRONT-END / BACKEND DASHBOARD PAYLOAD ===")
print(json.dumps(payload, indent=2))
