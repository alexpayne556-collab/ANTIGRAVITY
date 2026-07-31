from engine.calibration import apply_macro_regime_switch
from engine.classification import classify_candidate
from engine.gating import evaluate_disqualification_gates
from engine.dashboard import format_executive_briefing_card
from engine.ingestion import normalize_foresight_thesis

vix_index = 14.8

# 1. New S-Curve Foresight Thesis Logged at 9:00 AM ET
thesis_9am = normalize_foresight_thesis(
    technology_domain="HBM3e / HBM4 DRAM Test & Advanced Packaging Inspection",
    emerging_s_curve_trend="Omdia 2026 Forecast: Memory ICs > 50% of Semiconductor Revenue (July 31 Report)",
    physical_bottleneck_required="Wafer-level ion implantation & high-density KGD (Known Good Die) optical test probes",
    target_microcap_ticker="ACLS",
    estimated_lead_time_days=30,
    source_literature_url="https://semiengineering.com/chip-industry-week-in-review-149/"
)

# 2. Hourly Active Candidates
candidates_9am = [
    {
        'TICKER': 'AXTI',
        'SECTOR': 'SEMICONDUCTORS',
        'market_cap_m': 180.0,
        'cash_and_st_investments_m': 412.0,
        'quarterly_cash_burn_m': -11.0,
        'has_active_s3_atm': False,
        'has_primary_filing': True,
        'EVENT': 'Q2 Record Beat-and-Raise ($47.6M vs $30.4M Est) & Indium Phosphide InP CPO Inflection',
        'EVENT_DATE': '2026-07-31 to 2026-08-07',
        'MECHANISM': 'Co-packaged optics (CPO) optical engine yield bottleneck forces $22.3M Coherent supply prepay execution',
        'EXPECTED_BAND': '$58.00 - $78.00',
        'INITIAL_FALSIFIER_PRICE': 48.50,
        'CURRENT_PRICE_VERIFIED': '57.89',
        'PRICE_FETCHED_AT_UTC': '2026-07-31T13:00:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_PREMARKET_SESSION',
        'SOURCE_URL': 'https://www.sec.gov/Archives/edgar/data/1051627/000143774926025061/axti20260609_8k.htm',
        'pattern_code': 'P11'
    },
    {
        'TICKER': 'ACLS',
        'SECTOR': 'SEMICONDUCTORS',
        'market_cap_m': 280.0,
        'cash_and_st_investments_m': 120.0,
        'quarterly_cash_burn_m': -15.0,
        'has_active_s3_atm': False,
        'has_primary_filing': True,
        'EVENT': 'HBM3e/HBM4 DRAM Ion Implantation Demand & Q2 Earnings (Aug 6)',
        'EVENT_DATE': '2026-07-31 to 2026-08-06',
        'MECHANISM': 'Omdia July 31 report: Memory ICs > 50% of chip revenue with HBM3e testing/packaging bottlenecks lasting through 2027',
        'EXPECTED_BAND': '$120.00 - $138.00',
        'INITIAL_FALSIFIER_PRICE': 115.00,
        'CURRENT_PRICE_VERIFIED': '124.67',
        'PRICE_FETCHED_AT_UTC': '2026-07-31T13:00:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_PREMARKET_SESSION',
        'SOURCE_URL': 'https://semiengineering.com/chip-industry-week-in-review-149/',
        'pattern_code': 'P6'
    }
]

print("=== HOURLY INTRADAY THESIS SWEEP (9:00 AM ET) ===")
print("New Foresight Thesis Logged:", thesis_9am["THESIS_ID"], "->", thesis_9am["TECHNOLOGY_DOMAIN"])
print(f"Macro Regime: VIX = {vix_index}\n")

cards = []
for c in candidates_9am:
    passed, reason, enriched = evaluate_disqualification_gates(c)
    if passed:
        classification = classify_candidate(c['pattern_code'])
        c['HOLD_HORIZON'] = classification['ASSIGNED_BRANCH']
        c['HOLD_DESCRIPTION'] = classification['BRANCH_DESCRIPTION']
        c['FALSIFIER'] = f"${c['INITIAL_FALSIFIER_PRICE']:.2f}"
        adjusted = apply_macro_regime_switch(vix_index, c)
        card = format_executive_briefing_card(adjusted)
        cards.append(card)

for card in cards:
    print(card)
    print()
