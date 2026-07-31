from engine.calibration import apply_macro_regime_switch
from engine.classification import classify_candidate
from engine.gating import evaluate_disqualification_gates
from engine.dashboard import format_executive_briefing_card
from engine.ingestion import normalize_foresight_thesis

vix_index = 14.8

# 1. Midday Ingestion & Foresight
thesis_midday = normalize_foresight_thesis(
    technology_domain="CPO & Silicon Photonics Substrate Wafer Capacity",
    emerging_s_curve_trend="Omdia & TrendForce CPO Yield Bottleneck Report",
    physical_bottleneck_required="Indium Phosphide (InP) 6-inch Substrate Wafers",
    target_microcap_ticker="AXTI",
    estimated_lead_time_days=28,
    source_literature_url="https://www.sec.gov/Archives/edgar/data/1051627/000143774926025061/axti20260609_8k.htm"
)

# 2. Midday Market Movers & Attributions
midday_candidates = [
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
        'PRICE_FETCHED_AT_UTC': '2026-07-31T16:30:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_MIDDAY_SESSION',
        'SOURCE_URL': 'https://www.sec.gov/Archives/edgar/data/1051627/000143774926025061/axti20260609_8k.htm',
        'pattern_code': 'P11'
    },
    {
        'TICKER': 'SKYQ',
        'SECTOR': 'ENERGY_REFINING',
        'market_cap_m': 21.1,
        'cash_and_st_investments_m': 5.0,
        'quarterly_cash_burn_m': 2.4,
        'has_active_s3_atm': False,
        'has_primary_filing': True,
        'EVENT': 'Nevada Foreland Refinery Production Restart (+25% Rebound to $4.70)',
        'EVENT_DATE': '2026-07-31 to 2026-08-14',
        'MECHANISM': 'Nevada sole operating refinery localized supply monopoly; PRE 14A proxy vote is not active daily ATM selling',
        'EXPECTED_BAND': '$4.50 - $6.20',
        'INITIAL_FALSIFIER_PRICE': 3.80,
        'CURRENT_PRICE_VERIFIED': '4.70',
        'PRICE_FETCHED_AT_UTC': '2026-07-31T16:30:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_MIDDAY_SESSION',
        'SOURCE_URL': 'https://www.stocktitan.net/sec-filings/SKYQ/8-k-sky-quarry-inc-reports-material-event-082654131f6c.html',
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
        'PRICE_FETCHED_AT_UTC': '2026-07-31T16:30:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_MIDDAY_SESSION',
        'SOURCE_URL': 'https://news.lockheedmartin.com/2026-04-10-Lockheed-Martin-Secures-First-Contract-for-PAC-3-R-MSE-Accelerated-Production,-Strengthening-the-Arsenal-of-Freedom',
        'pattern_code': 'P6'
    }
]

print("=== MIDDAY MARKET ATTRIBUTION & HOURLY SWEEP (12:30 PM ET) ===")
print("Foresight Thesis Validated:", thesis_midday["THESIS_ID"], "->", thesis_midday["TECHNOLOGY_DOMAIN"])
print(f"Macro Regime: VIX = {vix_index}\n")

cards = []
for c in midday_candidates:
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
