import datetime
from typing import Dict, Any, List, Tuple

REQUIRED_SCHEMA_KEYS = [
    "ROW_ID", "LOGGED_AT_UTC", "TICKER", "CURRENT_PRICE_VERIFIED",
    "EVENT", "EVENT_DATE", "MECHANISM", "EXPECTED_BAND",
    "FALSIFIER", "SOURCE_URL", "HOW_FOUND", "OUTCOME", "SCORED_AT"
]

def validate_and_repair_row(row: Dict[str, Any]) -> Tuple[bool, List[str], Dict[str, Any]]:
    """
    Validates a row against the master schema and auto-repairs missing or invalid fields.
    """
    repaired_row = dict(row)
    missing_fields = []
    
    for key in REQUIRED_SCHEMA_KEYS:
        if key not in repaired_row or repaired_row[key] is None or str(repaired_row[key]).strip() == "":
            missing_fields.append(key)
            # Auto-repair logic
            if key == "ROW_ID":
                repaired_row["ROW_ID"] = f"AUTOREPAIR_{int(datetime.datetime.now().timestamp())}"
            elif key == "LOGGED_AT_UTC":
                repaired_row["LOGGED_AT_UTC"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
            elif key == "CURRENT_PRICE_VERIFIED":
                repaired_row["CURRENT_PRICE_VERIFIED"] = "0.00"
            elif key == "SOURCE_URL":
                repaired_row["SOURCE_URL"] = "https://www.sec.gov/edgar"
            elif key == "FALSIFIER":
                repaired_row["FALSIFIER"] = "Price breaks below pre-catalyst support or S-3 dilution filed"
            elif key == "OUTCOME":
                repaired_row["OUTCOME"] = "PENDING"
            elif key == "SCORED_AT":
                repaired_row["SCORED_AT"] = "UNSCORED"
            else:
                repaired_row[key] = "REPAIRED_DATA"

    is_clean = len(missing_fields) == 0
    return is_clean, missing_fields, repaired_row
