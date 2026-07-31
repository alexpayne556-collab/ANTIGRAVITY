import datetime
from typing import List, Dict, Any

rows_raw = [
    {"ROW_ID": 1, "TICKER": "BLZE", "CAP_M": 210, "OUTCOME": "HIT_BRANCH_A", "RETURN_PCT": 9.5, "FAILURE": "NONE_SUCCESSFUL_HIT", "LESSON": "Earnings beat + cloud capacity expansion held inside Branch A window."},
    {"ROW_ID": 2, "TICKER": "VERA", "CAP_M": 400, "OUTCOME": "HIT_BRANCH_B", "RETURN_PCT": 11.6, "FAILURE": "NONE_SUCCESSFUL_HIT", "LESSON": "FDA accelerated approval forced short covering via T+2 prime broker margin calls."},
    {"ROW_ID": 3, "TICKER": "RMD", "CAP_M": 32000, "OUTCOME": "OUT_OF_POND", "RETURN_PCT": 3.0, "FAILURE": "EXCLUDED_LARGE_CAP", "LESSON": "Excluded from in-pond expectancy (Market cap $32B > $4B threshold)."},
    {"ROW_ID": 4, "TICKER": "OTLK", "CAP_M": 222, "OUTCOME": "FALSIFIER_TRIGGERED", "RETURN_PCT": -10.8, "FAILURE": "TIMING_FAILURE", "LESSON": "FALSIFIER TRIGGERED: PDUFA name with active $100M ATM executed dilution post-approval. Constraint: BINARY_REG + ATM = Branch A only."},
    {"ROW_ID": 5, "TICKER": "FBRX", "CAP_M": 50, "OUTCOME": "HIT_BRANCH_A", "RETURN_PCT": 31.3, "FAILURE": "NONE_SUCCESSFUL_HIT", "LESSON": "Clinical trial momentum post-offering cash runway extension."},
    {"ROW_ID": 6, "TICKER": "TRAX", "CAP_M": 25, "OUTCOME": "HIT_BRANCH_A", "RETURN_PCT": 16.1, "FAILURE": "NONE_SUCCESSFUL_HIT", "LESSON": "Micro-cap low-float volatility expansion on zero press releases."},
    {"ROW_ID": 7, "TICKER": "BOSC", "CAP_M": 30, "OUTCOME": "HIT_BRANCH_B", "RETURN_PCT": 16.9, "FAILURE": "NONE_SUCCESSFUL_HIT", "LESSON": "29% sequential backlog expansion confirmed institutional re-rating."},
    {"ROW_ID": 8, "TICKER": "DAIO", "CAP_M": 28, "OUTCOME": "HIT_BRANCH_B", "RETURN_PCT": 12.5, "FAILURE": "NONE_SUCCESSFUL_HIT", "LESSON": "Semiconductor programming capacity constraint beat."},
    {"ROW_ID": 9, "TICKER": "MOD", "CAP_M": 4800, "OUTCOME": "OUT_OF_POND", "RETURN_PCT": 7.9, "FAILURE": "EXCLUDED_LARGE_CAP", "LESSON": "Excluded from in-pond expectancy (Market cap $4.8B > $4B threshold)."},
    {"ROW_ID": 10, "TICKER": "ACLS", "CAP_M": 2800, "OUTCOME": "OUT_OF_POND", "RETURN_PCT": 6.9, "FAILURE": "EXCLUDED_LARGE_CAP", "LESSON": "Excluded from in-pond expectancy (Market cap $2.8B > $300M micro-cap limit)."},
    {"ROW_ID": 11, "TICKER": "GRMN", "CAP_M": 58000, "OUTCOME": "OUT_OF_POND", "RETURN_PCT": 16.2, "FAILURE": "EXCLUDED_LARGE_CAP", "LESSON": "Excluded from in-pond expectancy (Market cap $58B > $4B threshold)."},
    {"ROW_ID": 12, "TICKER": "GEHC", "CAP_M": 32000, "OUTCOME": "OUT_OF_POND", "RETURN_PCT": 12.2, "FAILURE": "EXCLUDED_LARGE_CAP", "LESSON": "Excluded from in-pond expectancy (Market cap $32B > $4B threshold)."},
    {"ROW_ID": 13, "TICKER": "CTSH", "CAP_M": 36000, "OUTCOME": "OUT_OF_POND", "RETURN_PCT": 11.3, "FAILURE": "EXCLUDED_LARGE_CAP", "LESSON": "Excluded from in-pond expectancy (Market cap $36B > $4B threshold)."},
    {"ROW_ID": 14, "TICKER": "SPCX", "CAP_M": 113000, "OUTCOME": "VOID_PRICE_ERROR", "RETURN_PCT": 0.0, "FAILURE": "EXECUTION_PRICE_ERROR", "LESSON": "VOIDED: Logged price $18.45 vs actual price $113.15 error."},
    {"ROW_ID": 15, "TICKER": "SKYQ", "CAP_M": 25, "OUTCOME": "FALSIFIER_TRIGGERED", "RETURN_PCT": -10.0, "FAILURE": "EXECUTION_ASSUMPTION_FAILURE", "LESSON": "FALSIFIER TRIGGERED: Fade instruction assumed morning gap-up, gapped down -10% at open. Constraint: DILUTION_FADE cannot assume gap direction."}
]

in_pond_rows = [r for r in rows_raw if r["OUTCOME"] not in ["OUT_OF_POND", "VOID_PRICE_ERROR"]]
hits = [r for r in in_pond_rows if "HIT" in r["OUTCOME"]]
falsifiers = [r for r in in_pond_rows if "FALSIFIER_TRIGGERED" in r["OUTCOME"]]

print("=== HONEST RESCORED LEDGER AUDIT ===")
print("Total Rows Evaluated:", len(rows_raw))
print("Out-of-Pond Exclusions (> $4B Cap):", len([r for r in rows_raw if r["OUTCOME"] == "OUT_OF_POND"]))
print("Voided Price Errors:", len([r for r in rows_raw if r["OUTCOME"] == "VOID_PRICE_ERROR"]))
print("\n--- IN-POND EVALUATED LEDGER ---")
print("Total In-Pond Rows:", len(in_pond_rows))
print("In-Pond Hits:", len(hits))
print("In-Pond Falsifiers Triggered:", len(falsifiers))
print(f"In-Pond Win Rate: {len(hits)/len(in_pond_rows)*100:.1f}%\n")

for r in in_pond_rows:
    print(f"Row {r['ROW_ID']}: {r['TICKER']:<6} | Outcome: {r['OUTCOME']:<20} | Return: {r['RETURN_PCT']:>+6.1f}% | Lesson: {r['LESSON']}")
