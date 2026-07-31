from engine.calibration import apply_macro_regime_switch
from engine.classification import classify_candidate
from engine.gating import evaluate_disqualification_gates
from engine.dashboard import format_executive_briefing_card

vix_index = 14.8

evening_candidates = [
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
        'PRICE_FETCHED_AT_UTC': '2026-07-30T23:59:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_EXTENDED_SESSION',
        'SOURCE_URL': 'https://www.sec.gov/Archives/edgar/data/1051627/000143774926025061/axti20260609_8k.htm',
        'pattern_code': 'P11'
    },
    {
        'TICKER': 'USEA',
        'SECTOR': 'SHIPPING',
        'market_cap_m': 30.0,
        'cash_and_st_investments_m': 12.0,
        'quarterly_cash_burn_m': -1.5,
        'has_active_s3_atm': False,
        'has_primary_filing': True,
        'EVENT': 'Strait of Hormuz Transit Collapse & War-Risk Premium Rate Spike (0.3% to 7.5%)',
        'EVENT_DATE': '2026-07-31 to 2026-08-14',
        'MECHANISM': 'Cape of Good Hope rerouting increases ton-mile demand for dry bulk and product tanker fleet',
        'EXPECTED_BAND': '$2.80 - $4.10',
        'INITIAL_FALSIFIER_PRICE': 2.45,
        'CURRENT_PRICE_VERIFIED': '2.95',
        'PRICE_FETCHED_AT_UTC': '2026-07-30T23:59:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_EXTENDED_SESSION',
        'SOURCE_URL': 'https://sam.gov/workspace/contract/opp',
        'pattern_code': 'P6'
    },
    {
        'TICKER': 'PXS',
        'SECTOR': 'SHIPPING',
        'market_cap_m': 45.0,
        'cash_and_st_investments_m': 18.0,
        'quarterly_cash_burn_m': -2.0,
        'has_active_s3_atm': False,
        'has_primary_filing': True,
        'EVENT': 'Product Tanker Rerouting & Middle East Freight Rate Expansion',
        'EVENT_DATE': '2026-07-31 to 2026-08-14',
        'MECHANISM': 'Clean product tanker spot rate surge driven by Red Sea/Persian Gulf war-risk insurance escalation',
        'EXPECTED_BAND': '$4.20 - $5.80',
        'INITIAL_FALSIFIER_PRICE': 3.80,
        'CURRENT_PRICE_VERIFIED': '4.45',
        'PRICE_FETCHED_AT_UTC': '2026-07-30T23:59:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_EXTENDED_SESSION',
        'SOURCE_URL': 'https://www.sec.gov/edgar',
        'pattern_code': 'P6'
    },
    {
        'TICKER': 'CPS',
        'SECTOR': 'DEFENSE',
        'market_cap_m': 40.0,
        'cash_and_st_investments_m': 15.0,
        'quarterly_cash_burn_m': -0.8,
        'has_active_s3_atm': False,
        'has_primary_filing': True,
        'EVENT': 'Lockheed Martin PAC-3 MSE $4.7B Production Ramp Subcontract Flow',
        'EVENT_DATE': '2026-07-31 to 2026-08-21',
        'MECHANISM': 'Metal Matrix Composite (AlSiC) baseplate supply for missile seeker guidance thermal packaging',
        'EXPECTED_BAND': '$2.40 - $3.80',
        'INITIAL_FALSIFIER_PRICE': 2.10,
        'CURRENT_PRICE_VERIFIED': '2.52',
        'PRICE_FETCHED_AT_UTC': '2026-07-30T23:59:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_EXTENDED_SESSION',
        'SOURCE_URL': 'https://news.lockheedmartin.com/2026-04-10-Lockheed-Martin-Secures-First-Contract-for-PAC-3-R-MSE-Accelerated-Production,-Strengthening-the-Arsenal-of-Freedom',
        'pattern_code': 'P6'
    },
    {
        'TICKER': 'NLST',
        'SECTOR': 'SEMICONDUCTORS',
        'market_cap_m': 220.0,
        'cash_and_st_investments_m': 45.0,
        'quarterly_cash_burn_m': 4.0,
        'has_active_s3_atm': False,
        'has_primary_filing': True,
        'EVENT': 'Legacy DDR4 DRAM Orphan Demand & Contract Price Surge (+50% Q3)',
        'EVENT_DATE': '2026-07-31 to 2026-08-21',
        'MECHANISM': 'Micron EOL notices for DDR4 force industrial, embedded, and military computing buyers to lock up legacy module supply',
        'EXPECTED_BAND': '$2.15 - $3.40',
        'INITIAL_FALSIFIER_PRICE': 1.85,
        'CURRENT_PRICE_VERIFIED': '2.15',
        'PRICE_FETCHED_AT_UTC': '2026-07-30T23:59:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_EXTENDED_SESSION',
        'SOURCE_URL': 'https://www.sec.gov/edgar',
        'pattern_code': 'P11'
    }
]

print("=== EVENING THESIS & NEXT-DAY PREDICTIONS RUN ===")
print(f"Macro Regime: VIX = {vix_index} (Low Volatility Expansion Regime)\n")

cards = []
for c in evening_candidates:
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
