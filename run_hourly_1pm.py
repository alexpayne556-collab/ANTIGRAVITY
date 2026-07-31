from engine.calibration import apply_macro_regime_switch
from engine.classification import classify_candidate
from engine.gating import evaluate_disqualification_gates
from engine.dashboard import format_executive_briefing_card
from engine.ingestion import normalize_foresight_thesis

vix_index = 14.8

# 1. New S-Curve Foresight Thesis Logged at 1:00 PM ET
thesis_1pm = normalize_foresight_thesis(
    technology_domain="Nuclear Small Modular Reactor (SMR) Forging & Grid Interconnection",
    emerging_s_curve_trend="NRC EO 14300 Siting Guidance Modernization & Data Center SMR Power Deals",
    physical_bottleneck_required="Heavy reactor pressure vessel forgings & radiation-hardened control valves",
    target_microcap_ticker="NNBR",
    estimated_lead_time_days=30,
    source_literature_url="https://www.federalregister.gov/documents/2026/07/27/2026-15145/modernizing-reactor-licensing-safety-oversight-and-siting-practices-correction"
)

# 2. Hourly Active Candidates (Using Verified Fixed Exit Price Rules)
candidates_1pm = [
    {
        'TICKER': 'NNBR',
        'SECTOR': 'NUCLEAR_ENERGY',
        'market_cap_m': 210.0,
        'cash_and_st_investments_m': 45.0,
        'quarterly_cash_burn_m': 5.0,
        'has_active_s3_atm': False,
        'has_primary_filing': True,
        'EVENT': 'Precision Electrical Margin Expansion & SMR Heavy Forging Backlog (Q2 Earnings Aug 6)',
        'EVENT_DATE': '2026-07-31 to 2026-08-06',
        'MECHANISM': 'NRC EO 14300 nuclear reactor siting guidance modernization drives SMR pressure vessel component orders',
        'EXPECTED_BAND': '$3.00 - $3.85',
        'INITIAL_FALSIFIER_PRICE': 2.85,
        'CURRENT_PRICE_VERIFIED': '3.25',
        'PRICE_FETCHED_AT_UTC': '2026-07-31T17:15:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_LIVE_FEED',
        'SOURCE_URL': 'https://investors.nninc.com/news-releases/news-release-details/nn-inc-hold-second-quarter-2026-earnings-conference-call',
        'pattern_code': 'P3'
    },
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
        'PRICE_FETCHED_AT_UTC': '2026-07-31T17:15:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_LIVE_FEED',
        'SOURCE_URL': 'https://www.sec.gov/Archives/edgar/data/1051627/000143774926025061/axti20260609_8k.htm',
        'pattern_code': 'P11'
    }
]

print("=== HOURLY INTRADAY THESIS SWEEP (1:00 PM ET) ===")
print("New Foresight Thesis Logged:", thesis_1pm["THESIS_ID"], "->", thesis_1pm["TECHNOLOGY_DOMAIN"])
print(f"Macro Regime: VIX = {vix_index}\n")

cards = []
for c in candidates_1pm:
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
