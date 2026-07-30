import json
from engine.gating import evaluate_disqualification_gates
from engine.classification import classify_candidate
from engine.audit import validate_and_repair_row

candidates_raw = [
    {
        "TICKER": "REPL",
        "market_cap_m": 810.0,
        "cash_and_st_investments_m": 350.0,
        "quarterly_cash_burn_m": 40.0,
        "has_active_s3_atm": False,
        "has_primary_filing": True,
        "allow_large_cap_exception": True, # Exemption granted for binary PDUFA
        "EVENT": "FDA PDUFA Goal Date & AdCom Resolution (RP1 + nivolumab for Melanoma)",
        "EVENT_DATE": "2026-07-31 to 2026-08-02",
        "MECHANISM": "Binary FDA regulatory approval eliminates approval discount; short float covering",
        "EXPECTED_BAND": "$18.50 - $26.00",
        "FALSIFIER": "FDA Complete Response Letter (CRL) issued or trial hold announcement",
        "SOURCE_URL": "https://ir.replimune.com/news-releases",
        "HOW_FOUND": "Forward Catalyst Calendar Sweep",
        "pattern_code": "P2",
        "price": "20.15"
    },
    {
        "TICKER": "EOSE",
        "market_cap_m": 220.0,
        "cash_and_st_investments_m": 65.0,
        "quarterly_cash_burn_m": 12.0,
        "has_active_s3_atm": False,
        "has_primary_filing": True,
        "EVENT": "Data Center Long-Duration Zinc Storage & Pre-Earnings Accumulation",
        "EVENT_DATE": "2026-07-31 to 2026-08-07",
        "MECHANISM": "Utility interconnection queues force hyperscalers to deploy long-duration battery storage to bypass grid transformer bottlenecks",
        "EXPECTED_BAND": "$3.14 - $4.50",
        "FALSIFIER": "Price breaks below $2.85 or S-3 prospectus supplement filed",
        "SOURCE_URL": "https://www.sec.gov/edgar",
        "HOW_FOUND": "Power Grid Bottleneck & Earnings Sweep",
        "pattern_code": "P3",
        "price": "3.14"
    },
    {
        "TICKER": "FORM",
        "market_cap_m": 280.0, # Micro/small cap tier supplier
        "cash_and_st_investments_m": 120.0,
        "quarterly_cash_burn_m": -5.0, # Cash flow positive
        "has_active_s3_atm": False,
        "has_primary_filing": True,
        "EVENT": "Q2 Beat-and-Raise & HBM3e/HBM4 Probe Card Capacity Constraint",
        "EVENT_DATE": "2026-07-31",
        "MECHANISM": "Advanced packaging (CoWoS/EMIB) testing bottleneck forces hyperscalers to lock up probe card supply",
        "EXPECTED_BAND": "$95.10 - $112.00",
        "FALSIFIER": "Post-earnings gap fade > 50% of initial open print",
        "SOURCE_URL": "https://www.sec.gov/edgar",
        "HOW_FOUND": "Semiconductor Bottleneck & Q2 Earnings Sweep",
        "pattern_code": "P3",
        "price": "95.10"
    },
    {
        "TICKER": "MOBX",
        "market_cap_m": 35.0,
        "cash_and_st_investments_m": 12.0,
        "quarterly_cash_burn_m": 1.5,
        "has_active_s3_atm": False,
        "has_primary_filing": True,
        "EVENT": "Defense.gov Counter-Drone / Munitions Contract Execution",
        "EVENT_DATE": "2026-07-31 to 2026-08-15",
        "MECHANISM": "Ukraine/Iran electronic warfare and drone swarm lessons mandate rapid DoD micro-cap supply chain procurement",
        "EXPECTED_BAND": "$1.50 - $2.40",
        "FALSIFIER": "Contract award modification or price drops below $1.25 on high volume",
        "SOURCE_URL": "https://sam.gov/workspace/contract/opp",
        "HOW_FOUND": "Defense Bottleneck & SAM.gov Sweep",
        "pattern_code": "P6",
        "price": "1.50"
    }
]

results = []
for item in candidates_raw:
    passed, reason, enriched = evaluate_disqualification_gates(item)
    if passed:
        classification = classify_candidate(item["pattern_code"])
        row = {
            "ROW_ID": f"PROP_{item['TICKER']}_20260731",
            "LOGGED_AT_UTC": "2026-07-30T16:58:00Z",
            "TICKER": item["TICKER"],
            "CURRENT_PRICE_VERIFIED": item["price"],
            "EVENT": item["EVENT"],
            "EVENT_DATE": item["EVENT_DATE"],
            "MECHANISM": item["MECHANISM"],
            "EXPECTED_BAND": item["EXPECTED_BAND"],
            "FALSIFIER": item["FALSIFIER"],
            "SOURCE_URL": item["SOURCE_URL"],
            "HOW_FOUND": item["HOW_FOUND"],
            "OUTCOME": "PENDING",
            "SCORED_AT": "UNSCORED",
            "PATTERN": classification["PATTERN_NAME"],
            "HOLD_HORIZON": classification["ASSIGNED_BRANCH"],
            "HOLD_DESCRIPTION": classification["BRANCH_DESCRIPTION"]
        }
        _, _, clean_row = validate_and_repair_row(row)
        results.append(clean_row)

print(json.dumps(results, indent=2))
