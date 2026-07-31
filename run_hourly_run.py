from engine.calibration import apply_macro_regime_switch
from engine.classification import classify_candidate
from engine.gating import evaluate_disqualification_gates
from engine.dashboard import format_executive_briefing_card
from engine.ingestion import normalize_foresight_thesis

vix_index = 14.8

# 1. Hourly Precursor Thesis Addition
thesis_8am = normalize_foresight_thesis(
    technology_domain="Submarine & Naval Munitions Power Systems",
    emerging_s_curve_trend="U.S. Navy $76.6B Submarine Industrial Base Expansion",
    physical_bottleneck_required="High-reliability thermal management & naval ceramic matrix composites",
    target_microcap_ticker="CPS",
    estimated_lead_time_days=45,
    source_literature_url="https://www.marinelog.com/offshore/seacor-marine-is-evaluating-potential-strategic-alternatives/"
)

# 2. Hourly Active Candidates
hourly_candidates = [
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
        'PRICE_FETCHED_AT_UTC': '2026-07-31T12:00:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_PREMARKET_SESSION',
        'SOURCE_URL': 'https://www.sec.gov/Archives/edgar/data/1051627/000143774926025061/axti20260609_8k.htm',
        'pattern_code': 'P11'
    },
    {
        'TICKER': 'CPS',
        'SECTOR': 'DEFENSE',
        'market_cap_m': 40.0,
        'cash_and_st_investments_m': 15.0,
        'quarterly_cash_burn_m': -0.8,
        'has_active_s3_atm': False,
        'has_primary_filing': True,
        'EVENT': 'U.S. Navy $76.6B Submarine Investment & PAC-3 Production Ramp Flow',
        'EVENT_DATE': '2026-07-31 to 2026-08-21',
        'MECHANISM': 'Metal Matrix Composite (AlSiC) baseplate supply for naval electronics and missile seeker guidance packaging',
        'EXPECTED_BAND': '$2.40 - $3.80',
        'INITIAL_FALSIFIER_PRICE': 2.10,
        'CURRENT_PRICE_VERIFIED': '2.52',
        'PRICE_FETCHED_AT_UTC': '2026-07-31T12:00:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_PREMARKET_SESSION',
        'SOURCE_URL': 'https://news.lockheedmartin.com/2026-04-10-Lockheed-Martin-Secures-First-Contract-for-PAC-3-R-MSE-Accelerated-Production,-Strengthening-the-Arsenal-of-Freedom',
        'pattern_code': 'P6'
    }
]

print("=== HOURLY INTRADAY THESIS SWEEP (8:00 AM ET) ===")
print("New Foresight Thesis Logged:", thesis_8am["THESIS_ID"], "->", thesis_8am["TECHNOLOGY_DOMAIN"])
print(f"Macro Regime: VIX = {vix_index}\n")

cards = []
for c in hourly_candidates:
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
