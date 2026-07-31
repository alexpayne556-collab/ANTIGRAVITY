from engine.calibration import apply_macro_regime_switch
from engine.classification import classify_candidate
from engine.gating import evaluate_disqualification_gates
from engine.dashboard import format_executive_briefing_card

vix_index = 14.8

premarket_candidates = [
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
        'PRICE_FETCHED_AT_UTC': '2026-07-31T11:25:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_PREMARKET_SESSION',
        'SOURCE_URL': 'https://www.sec.gov/Archives/edgar/data/1051627/000143774926025061/axti20260609_8k.htm',
        'pattern_code': 'P11'
    },
    {
        'TICKER': 'REPL',
        'SECTOR': 'BIOTECH',
        'market_cap_m': 810.0,
        'cash_and_st_investments_m': 350.0,
        'quarterly_cash_burn_m': 40.0,
        'has_active_s3_atm': False,
        'has_primary_filing': True,
        'allow_large_cap_exception': True,
        'EVENT': 'FDA PDUFA Goal Date & AdCom Resolution (RP1 + nivolumab for Melanoma)',
        'EVENT_DATE': '2026-07-31 to 2026-08-02',
        'MECHANISM': 'Binary FDA regulatory approval eliminates approval discount; short float covering',
        'EXPECTED_BAND': '$18.50 - $26.00',
        'INITIAL_FALSIFIER_PRICE': 17.00,
        'CURRENT_PRICE_VERIFIED': '20.15',
        'PRICE_FETCHED_AT_UTC': '2026-07-31T11:25:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_PREMARKET_SESSION',
        'SOURCE_URL': 'https://ir.replimune.com/news-releases',
        'pattern_code': 'P2'
    },
    {
        'TICKER': 'EOSE',
        'SECTOR': 'POWER_GRID',
        'market_cap_m': 220.0,
        'cash_and_st_investments_m': 65.0,
        'quarterly_cash_burn_m': 12.0,
        'has_active_s3_atm': False,
        'has_primary_filing': True,
        'EVENT': 'Data Center Long-Duration Zinc Storage & Pre-Earnings Accumulation',
        'EVENT_DATE': '2026-07-31 to 2026-08-07',
        'MECHANISM': 'Utility interconnection queues force hyperscalers to deploy long-duration battery storage to bypass grid transformer bottlenecks',
        'EXPECTED_BAND': '$3.14 - $4.50',
        'INITIAL_FALSIFIER_PRICE': 2.85,
        'CURRENT_PRICE_VERIFIED': '3.14',
        'PRICE_FETCHED_AT_UTC': '2026-07-31T11:25:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_PREMARKET_SESSION',
        'SOURCE_URL': 'https://www.sec.gov/edgar',
        'pattern_code': 'P3'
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
        'PRICE_FETCHED_AT_UTC': '2026-07-31T11:25:00Z',
        'PRICE_SOURCE': 'ROBINHOOD_MCP_PREMARKET_SESSION',
        'SOURCE_URL': 'https://news.lockheedmartin.com/2026-04-10-Lockheed-Martin-Secures-First-Contract-for-PAC-3-R-MSE-Accelerated-Production,-Strengthening-the-Arsenal-of-Freedom',
        'pattern_code': 'P6'
    }
]

print("=== PRE-MARKET LAUNCH PAD RUN (JULY 31, 2026) ===")
print(f"Macro Regime: VIX = {vix_index} (Low Volatility Expansion Regime)\n")

cards = []
for c in premarket_candidates:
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
