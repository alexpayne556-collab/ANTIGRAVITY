import json
from engine.gating import (
    evaluate_disqualification_gates,
    calculate_trailing_falsifier,
    apply_sector_concentration_guardrails
)
from engine.classification import classify_candidate
from engine.calibration import apply_macro_regime_switch
from engine.dashboard import format_executive_briefing_card

# 1. Candidate Ingestion Pool
candidates_raw = [
    {
        "TICKER": "REPL",
        "SECTOR": "BIOTECH",
        "market_cap_m": 810.0,
        "cash_and_st_investments_m": 350.0,
        "quarterly_cash_burn_m": 40.0,
        "has_active_s3_atm": False,
        "has_primary_filing": True,
        "allow_large_cap_exception": True,
        "EVENT": "FDA PDUFA Goal Date (RP1 + nivolumab for Melanoma)",
        "EVENT_DATE": "2026-07-31 to 2026-08-02",
        "MECHANISM": "Binary FDA regulatory approval eliminates discount; short float covering",
        "EXPECTED_BAND": "$18.50 - $26.00",
        "FALSIFIER": "$17.00",
        "INITIAL_FALSIFIER_PRICE": 17.00,
        "CURRENT_PRICE": 20.15,
        "HIGHEST_PRICE_REACHED": 22.80, # Position advanced > 10%
        "ATR_14": 0.85,
        "SOURCE_URL": "https://ir.replimune.com/news-releases",
        "pattern_code": "P2"
    },
    {
        "TICKER": "EOSE",
        "SECTOR": "POWER_GRID",
        "market_cap_m": 220.0,
        "cash_and_st_investments_m": 65.0,
        "quarterly_cash_burn_m": 12.0,
        "has_active_s3_atm": False,
        "has_primary_filing": True,
        "EVENT": "Data Center Long-Duration Storage & Pre-Earnings Accumulation",
        "EVENT_DATE": "2026-07-31 to 2026-08-07",
        "MECHANISM": "Interconnection queues force deployment of long-duration zinc storage",
        "EXPECTED_BAND": "$3.14 - $4.50",
        "FALSIFIER": "$2.85",
        "INITIAL_FALSIFIER_PRICE": 2.85,
        "CURRENT_PRICE": 3.14,
        "HIGHEST_PRICE_REACHED": 3.20,
        "ATR_14": 0.18,
        "SOURCE_URL": "https://www.sec.gov/edgar",
        "pattern_code": "P3"
    },
    {
        "TICKER": "FORM",
        "SECTOR": "SEMICONDUCTORS",
        "market_cap_m": 280.0,
        "cash_and_st_investments_m": 120.0,
        "quarterly_cash_burn_m": -5.0,
        "has_active_s3_atm": False,
        "has_primary_filing": True,
        "EVENT": "Q2 Beat-and-Raise & HBM3e Probe Card Capacity Constraint",
        "EVENT_DATE": "2026-07-31",
        "MECHANISM": "CoWoS advanced packaging testing bottleneck forces probe card lockup",
        "EXPECTED_BAND": "$95.10 - $112.00",
        "FALSIFIER": "$88.00",
        "INITIAL_FALSIFIER_PRICE": 88.00,
        "CURRENT_PRICE": 95.10,
        "HIGHEST_PRICE_REACHED": 108.50, # Advanced > 10%
        "ATR_14": 3.20,
        "SOURCE_URL": "https://www.sec.gov/edgar",
        "pattern_code": "P3"
    },
    {
        "TICKER": "MOBX",
        "SECTOR": "DEFENSE",
        "market_cap_m": 35.0,
        "cash_and_st_investments_m": 12.0,
        "quarterly_cash_burn_m": 1.5,
        "has_active_s3_atm": False,
        "has_primary_filing": True,
        "EVENT": "Defense.gov Counter-Drone Munitions Contract Execution",
        "EVENT_DATE": "2026-07-31 to 2026-08-15",
        "MECHANISM": "Ukraine/Iran drone swarm lessons mandate rapid DoD micro-cap supply chain procurement",
        "EXPECTED_BAND": "$1.50 - $2.40",
        "FALSIFIER": "$1.25",
        "INITIAL_FALSIFIER_PRICE": 1.25,
        "CURRENT_PRICE": 1.50,
        "HIGHEST_PRICE_REACHED": 1.55,
        "ATR_14": 0.12,
        "SOURCE_URL": "https://sam.gov/workspace/contract/opp",
        "pattern_code": "P6"
    }
]

# 2. Market Macro Input (VIX Index = 14.2 -> Low Volatility Expansion)
vix_current = 14.2

print("=== UPGRADED CATALYST TRADING ENGINE PIPELINE RUN ===")
print(f"Current Market Macro: VIX = {vix_current} (Low Volatility Expansion Regime)")
print("Applying Disqualification Gates, Sector Guardrails, Macro Switching, Trailing Stops, & Decision Cards...\n")

# Step 1: Disqualification Gating
gated_pool = []
for item in candidates_raw:
    passed, reason, enriched = evaluate_disqualification_gates(item)
    if passed:
        classification = classify_candidate(item["pattern_code"])
        item["CURRENT_PRICE_VERIFIED"] = str(item["CURRENT_PRICE"])
        item["HOLD_HORIZON"] = classification["ASSIGNED_BRANCH"]
        item["HOLD_DESCRIPTION"] = classification["BRANCH_DESCRIPTION"]
        gated_pool.append(item)

# Step 2: Sector Concentration Guardrails (Limit <= 40% per sector)
sector_filtered = apply_sector_concentration_guardrails(gated_pool, max_sector_pct=0.40, max_total_propositions=4)

# Step 3 & 4: Macro Regime Switch & Dynamic Trailing Falsifiers & Briefing Cards
final_cards = []
for cand in sector_filtered:
    # Apply Macro Regime Adjustment
    regime_adjusted = apply_macro_regime_switch(vix_current, cand)
    
    # Calculate Dynamic Trailing Falsifier
    trailing_stop = calculate_trailing_falsifier(
        current_price=cand["CURRENT_PRICE"],
        highest_price_reached=cand["HIGHEST_PRICE_REACHED"],
        atr_14=cand["ATR_14"],
        initial_falsifier_price=cand["INITIAL_FALSIFIER_PRICE"]
    )
    regime_adjusted["FALSIFIER"] = f"${trailing_stop:.2f} (Trailing Stop Active)" if trailing_stop > cand["INITIAL_FALSIFIER_PRICE"] else f"${cand['INITIAL_FALSIFIER_PRICE']:.2f} (Initial Stop)"
    
    card = format_executive_briefing_card(regime_adjusted)
    final_cards.append(card)

for c in final_cards:
    print(c)
    print()
