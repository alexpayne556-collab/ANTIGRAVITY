from engine.post_mortem import run_post_mortem_analysis

scored_hits = [
    {
        "TICKER": "BLZE",
        "PATTERN_CODE": "P3",
        "MECHANISM_NAME": "P3: Earnings Beat & Cloud Capacity Expansion",
        "OUTCOME": "HIT_BRANCH_A",
        "RETURN_PCT": 9.5,
        "SECTOR_ETF_RETURN_PCT": 1.2, # Cloud / Software ETF
        "PRIMARY_DISCLOSURE_DATE_ISO": "2026-07-28",
        "LOGGED_AT_UTC": "2026-07-28T12:00:00Z",
        "FALSIFIER": "$5.20"
    },
    {
        "TICKER": "VERA",
        "PATTERN_CODE": "P2",
        "MECHANISM_NAME": "P2: FDA Accelerated Approval & Short Squeeze",
        "OUTCOME": "HIT_BRANCH_B",
        "RETURN_PCT": 11.6,
        "SECTOR_ETF_RETURN_PCT": 0.8, # XBI Biotech ETF
        "PRIMARY_DISCLOSURE_DATE_ISO": "2026-07-28",
        "LOGGED_AT_UTC": "2026-07-28T12:00:00Z",
        "FALSIFIER": "Volume drops below 300% 30D avg"
    },
    {
        "TICKER": "FBRX",
        "PATTERN_CODE": "P7",
        "MECHANISM_NAME": "P7: Clinical Momentum Post-Offering",
        "OUTCOME": "HIT_BRANCH_A",
        "RETURN_PCT": 31.3,
        "SECTOR_ETF_RETURN_PCT": 0.8, # XBI Biotech ETF
        "PRIMARY_DISCLOSURE_DATE_ISO": "2026-07-28",
        "LOGGED_AT_UTC": "2026-07-28T12:00:00Z",
        "FALSIFIER": "Price drops below $2.10"
    },
    {
        "TICKER": "TRAX",
        "PATTERN_CODE": "P7",
        "MECHANISM_NAME": "P7: Micro-Cap Low-Float Volatility Squeeze",
        "OUTCOME": "HIT_BRANCH_A",
        "RETURN_PCT": 16.1,
        "SECTOR_ETF_RETURN_PCT": 0.8, # XBI Biotech ETF
        "PRIMARY_DISCLOSURE_DATE_ISO": "2026-07-28",
        "LOGGED_AT_UTC": "2026-07-28T12:00:00Z",
        "FALSIFIER": "Price breaks below $2.80"
    },
    {
        "TICKER": "BOSC",
        "PATTERN_CODE": "P3",
        "MECHANISM_NAME": "P3: 29% Sequential Backlog Expansion",
        "OUTCOME": "HIT_BRANCH_B",
        "RETURN_PCT": 16.9,
        "SECTOR_ETF_RETURN_PCT": 1.5, # Industrial / Tech ETF
        "PRIMARY_DISCLOSURE_DATE_ISO": "2026-07-28",
        "LOGGED_AT_UTC": "2026-07-28T12:00:00Z",
        "FALSIFIER": "Revenue drop > 10%"
    },
    {
        "TICKER": "DAIO",
        "PATTERN_CODE": "P3",
        "MECHANISM_NAME": "P3: Semiconductor Programming Capacity Beat",
        "OUTCOME": "HIT_BRANCH_B",
        "RETURN_PCT": 12.5,
        "SECTOR_ETF_RETURN_PCT": 2.1, # SOXX Semiconductor ETF
        "PRIMARY_DISCLOSURE_DATE_ISO": "2026-07-29",
        "LOGGED_AT_UTC": "2026-07-29T12:00:00Z",
        "FALSIFIER": "Backlog contraction > 15%"
    },
    {
        "TICKER": "FORM",
        "PATTERN_CODE": "P3",
        "MECHANISM_NAME": "P3: Advanced Packaging Probe Card Beat & Raise",
        "OUTCOME": "HIT_BRANCH_A",
        "RETURN_PCT": 25.7,
        "SECTOR_ETF_RETURN_PCT": 12.0, # SMH Semiconductor ETF (+12.0% surge)
        "PRIMARY_DISCLOSURE_DATE_ISO": "2026-07-29",
        "LOGGED_AT_UTC": "2026-07-30T12:00:00Z",
        "FALSIFIER": "Gap fade > 50% of open print"
    }
]

print("=== RETROACTIVE POST-MORTEM ANALYSIS ON ALL 7 SCORED HITS ===")
results = []
pattern_car_sum = {}
pattern_car_count = {}

for h in scored_hits:
    pm = run_post_mortem_analysis(h)
    results.append(pm)
    
    code = h["PATTERN_CODE"]
    car = pm["ABNORMAL_RETURN_CAR"]
    pattern_car_sum[code] = pattern_car_sum.get(code, 0.0) + car
    pattern_car_count[code] = pattern_car_count.get(code, 0) + 1

for res in results:
    print(f"Ticker: {res['TICKER']:<6} | Return: +{res['STOCK_RETURN_PCT']:>4.1f}% | Sector: +{res['SECTOR_ETF_RETURN_PCT']:>4.1f}% | CAR: +{res['ABNORMAL_RETURN_CAR']:>4.1f}% | Assessment: {res['MECHANISM_ASSESSMENT']}")

print("\n--- CAR BY MECHANISM CLASS ---")
highest_car_code = None
highest_avg_car = -999.0

for code in pattern_car_sum:
    avg_car = pattern_car_sum[code] / pattern_car_count[code]
    print(f"Pattern {code}: Average CAR = +{avg_car:.2f}% across {pattern_car_count[code]} hits")
    if avg_car > highest_avg_car:
        highest_avg_car = avg_car
        highest_car_code = code

print(f"\nHIGHEST CAR MECHANISM CLASS: Pattern {highest_car_code} with +{highest_avg_car:.2f}% Average CAR")
