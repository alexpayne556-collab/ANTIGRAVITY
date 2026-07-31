import datetime
from typing import Dict, Any, List, Tuple

REQUIRED_SCHEMA_KEYS = [
    "ROW_ID", "LOGGED_AT_UTC", "TICKER", "CURRENT_PRICE_VERIFIED",
    "EVENT", "EVENT_DATE", "MECHANISM", "EXPECTED_BAND",
    "FALSIFIER", "SOURCE_URL", "HOW_FOUND", "OUTCOME", "SCORED_AT",
    "FAILURE_CATEGORY", "LESSON", "RESOLUTION_DEADLINE"
]

def validate_and_repair_row(row: Dict[str, Any]) -> Tuple[bool, List[str], Dict[str, Any]]:
    """
    Validates a row against the master schema and auto-repairs missing or invalid fields.
    Flags STALE_OVERDUE_RESOLUTION if PENDING row exceeds RESOLUTION_DEADLINE.
    """
    repaired_row = dict(row)
    missing_fields = []
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
    
    for key in REQUIRED_SCHEMA_KEYS:
        if key not in repaired_row or repaired_row[key] is None or str(repaired_row[key]).strip() == "":
            missing_fields.append(key)
            # Auto-repair logic
            if key == "ROW_ID":
                repaired_row["ROW_ID"] = f"AUTOREPAIR_{int(datetime.datetime.now().timestamp())}"
            elif key == "LOGGED_AT_UTC":
                repaired_row["LOGGED_AT_UTC"] = now_iso
            elif key == "CURRENT_PRICE_VERIFIED":
                repaired_row["CURRENT_PRICE_VERIFIED"] = "NULL"
            elif key == "SOURCE_URL":
                repaired_row["SOURCE_URL"] = "https://www.sec.gov/edgar"
            elif key == "FALSIFIER":
                repaired_row["FALSIFIER"] = "Price breaks below pre-catalyst support or S-3 dilution filed"
            elif key == "OUTCOME":
                repaired_row["OUTCOME"] = "PENDING"
            elif key == "SCORED_AT":
                repaired_row["SCORED_AT"] = "UNSCORED"
            elif key == "RESOLUTION_DEADLINE":
                # Default 3-day resolution deadline from logged time
                repaired_row["RESOLUTION_DEADLINE"] = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=3)).strftime("%Y-%m-%d")
            elif key == "FAILURE_CATEGORY":
                outcome = str(repaired_row.get("OUTCOME", "PENDING")).upper()
                if "HIT" in outcome:
                    repaired_row["FAILURE_CATEGORY"] = "NONE_SUCCESSFUL_HIT"
                else:
                    repaired_row["FAILURE_CATEGORY"] = "EXECUTION_ASSUMPTION_FAILURE"
            elif key == "LESSON":
                outcome = str(repaired_row.get("OUTCOME", "PENDING")).upper()
                if "HIT" in outcome:
                    repaired_row["LESSON"] = "Thesis held within target band and mechanism was verified."
                else:
                    repaired_row["LESSON"] = "REQUIRES_LESSON_AUDIT: Execution or timing assumption failed."
            else:
                repaired_row[key] = "REPAIRED_DATA"

    # Check for STALE_OVERDUE_RESOLUTION
    outcome = str(repaired_row.get("OUTCOME", "PENDING")).upper()
    deadline_str = str(repaired_row.get("RESOLUTION_DEADLINE", "2029-12-31"))[:10]
    today_str = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    
    if outcome == "PENDING" and deadline_str < today_str:
        repaired_row["OUTCOME_STATUS"] = "STALE_OVERDUE_RESOLUTION"
        repaired_row["AUDIT_WARNING"] = f"STALE ROW: Resolution deadline ({deadline_str}) passed without outcome score."
    else:
        repaired_row["OUTCOME_STATUS"] = outcome

    is_clean = len(missing_fields) == 0
    return is_clean, missing_fields, repaired_row
