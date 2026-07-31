from engine.calibration import apply_macro_regime_switch
from engine.classification import classify_candidate
from engine.gating import evaluate_disqualification_gates
from engine.dashboard import format_executive_briefing_card
from engine.ingestion import normalize_foresight_thesis

vix_index = 14.8

# 1. New S-Curve Foresight Thesis Logged at 11:00 AM ET
thesis_11am = normalize_foresight_thesis(
    technology_domain="Western U.S. Localized Refining & Heavy Oil Sands Recycling",
    emerging_s_curve_trend="Foreland Nevada Refinery Production Restart (Nevada's Sole Operating Refinery)",
    physical_bottleneck_required="Regional refining capacity & Utah PR Spring 180M-barrel asphalt shingle recycling",
    target_microcap_ticker="SKYQ",
    estimated_lead_time_days=30,
    source_literature_url="https://www.stocktitan.net/news/SKYQ/sky-quarry-s-180-million-barrel-oil-sands-asset-subject-to-rfp-for-zzp8g64pvifl.html"
)

# 2. Hourly Active Candidates
candidates_11am = [
    {
        'TICKER': 'SKYQ',
        'SECTOR': 'ENERGY_REFINING',
        'market_cap_m': 21.1,
        'cash_and_st_investments_m': 5.0,
        'quarterly_cash_burn_m': 2.4,
        'has_active_s3_atm': False,  # Proxy PRE 14A vote on Sept 18, NOT active daily ATM selling
        'has_primary_filing': True,
        'EVENT': 'Nevada Foreland Refinery Production Restart (+25% Rebound to $4.70)',
        'EVENT_DATE': '2026-07-31 to 2026-08-14',
        'MECHANISM': 'Nevada sole operating refinery localized supply monopoly; proxy vote overhang (Sept 18 PRE 14A) is not active daily ATM selling',
        'EXPECTED_BAND': '$4.50 - $6.20',
        'INITIAL_FALSIFIER_PRICE': 3.80,
        'CURRENT_PRICE_VERIFIED': '4.70',
        'PRICE_FETCHED_AT_UTC': '2026-07-31T15:00:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_INTRADAY_SESSION',
        'SOURCE_URL': 'https://www.stocktitan.net/sec-filings/SKYQ/8-k-sky-quarry-inc-reports-material-event-082654131f6c.html',
        'pattern_code': 'P11'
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
        'PRICE_FETCHED_AT_UTC': '2026-07-31T15:00:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_INTRADAY_SESSION',
        'SOURCE_URL': 'https://www.sec.gov/Archives/edgar/data/1051627/000143774926025061/axti20260609_8k.htm',
        'pattern_code': 'P11'
    }
]

print("=== HOURLY INTRADAY THESIS SWEEP (11:00 AM ET) ===")
print("New Foresight Thesis Logged:", thesis_11am["THESIS_ID"], "->", thesis_11am["TECHNOLOGY_DOMAIN"])
print(f"Macro Regime: VIX = {vix_index}\n")

cards = []
for c in candidates_11am:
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
