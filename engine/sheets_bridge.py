import urllib.request
import csv
import io
import datetime
from typing import List, Dict, Any

DEFAULT_SPREADSHEET_ID = "1qqYgMnJigOozGVped1LwkQqNRCEraxN4H42Wa_M-7O0"

def get_google_sheet_csv_export_url(spreadsheet_id: str, tab_name: str = "Sheet1") -> str:
    """
    Constructs a direct CSV export URL for any Google Sheet tab.
    Allows local Python scripts, VS Code, or Claude Code to pull live data without complex OAuth.
    """
    safe_tab = tab_name.replace(" ", "%20")
    return f"https://docs.google.com/spreadsheets/d/{spreadsheet_id}/gviz/tq?tqx=out:csv&sheet={safe_tab}"

def fetch_live_sheet_rows_via_url(csv_url: str) -> List[Dict[str, Any]]:
    """
    Fetches live sheet CSV data over HTTP and parses into structured dictionaries.
    """
    try:
        req = urllib.request.Request(csv_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as response:
            csv_text = response.read().decode('utf-8')
            reader = csv.DictReader(io.StringIO(csv_text))
            return [dict(row) for row in reader]
    except Exception as e:
        return []

def filter_active_propositions(
    rows: List[Dict[str, Any]],
    max_age_days: int = 14
) -> Dict[str, Any]:
    """
    Filters out old/outdated predictions and returns active live propositions.
    Rows with OUTCOME == 'PENDING' or recent timestamps are kept active.
    """
    now_utc = datetime.datetime.now(datetime.timezone.utc)
    active_propositions = []
    archived_count = 0

    for row in rows:
        outcome = row.get("OUTCOME", "PENDING").upper()
        logged_at_str = row.get("LOGGED_AT_UTC", "")
        
        is_pending = outcome in ["PENDING", "", "ACTIVE"]
        
        # Age check
        is_recent = True
        if logged_at_str:
            try:
                logged_dt = datetime.datetime.fromisoformat(logged_at_str.replace("Z", "+00:00"))
                age_days = (now_utc - logged_dt).days
                if age_days > max_age_days and not is_pending:
                    is_recent = False
            except ValueError:
                pass

        if is_pending or is_recent:
            active_propositions.append(row)
        else:
            archived_count += 1

    return {
        "TIMESTAMP_UTC": now_utc.isoformat(),
        "TOTAL_ROWS_EVALUATED": len(rows),
        "ACTIVE_PROPOSITIONS_COUNT": len(active_propositions),
        "ARCHIVED_OUTDATED_COUNT": archived_count,
        "ACTIVE_PROPOSITIONS": active_propositions
    }

def get_live_proposition_feed(spreadsheet_id: str = DEFAULT_SPREADSHEET_ID) -> Dict[str, Any]:
    """
    One-line bridge function: pulls live predictions from Google Sheet, filters outdated rows,
    and returns a clean active proposition payload ready for VS Code or Claude Code.
    """
    csv_url = get_google_sheet_csv_export_url(spreadsheet_id, "Sheet1")
    rows = fetch_live_sheet_rows_via_url(csv_url)
    return filter_active_propositions(rows)
