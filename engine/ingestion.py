import datetime
from typing import Dict, Any, Optional

def normalize_raw_item(
    ticker: str,
    event: str,
    source_type: str,
    source_url: str,
    how_found: str,
    raw_payload: Optional[Dict[str, Any]] = None,
    social_volume_spike_pct: float = 0.0
) -> Dict[str, Any]:
    """
    Normalizes raw scraped items into the master ingestion schema.
    """
    now_utc = datetime.datetime.now(datetime.timezone.utc).isoformat()
    return {
        "LOGGED_AT_UTC": now_utc,
        "TICKER": ticker.upper().strip(),
        "EVENT": event.strip(),
        "SOURCE_TYPE": source_type.strip(),
        "SOURCE_URL": source_url.strip(),
        "HOW_FOUND": how_found.strip(),
        "RAW_PAYLOAD": raw_payload or {},
        "SOCIAL_VOLUME_SPIKE_PCT": social_volume_spike_pct
    }

def normalize_foresight_thesis(
    technology_domain: str,
    emerging_s_curve_trend: str,
    physical_bottleneck_required: str,
    target_microcap_ticker: str,
    estimated_lead_time_days: int,
    source_literature_url: str
) -> Dict[str, Any]:
    """
    Normalizes independent foresight hypotheses before official SEC/FDA filings occur.
    Logs to the Forward_Invention_Theses tab in the Forward Catalyst Calendar.
    """
    now_utc = datetime.datetime.now(datetime.timezone.utc).isoformat()
    return {
        "LOGGED_AT_UTC": now_utc,
        "THESIS_ID": f"THESIS_{target_microcap_ticker.upper()}_{int(datetime.datetime.now().timestamp())}",
        "TECHNOLOGY_DOMAIN": technology_domain.strip(),
        "EMERGING_S_CURVE_TREND": emerging_s_curve_trend.strip(),
        "PHYSICAL_BOTTLENECK_REQUIRED": physical_bottleneck_required.strip(),
        "TARGET_MICROCAP_TICKER": target_microcap_ticker.upper().strip(),
        "ESTIMATED_LEAD_TIME_DAYS": estimated_lead_time_days,
        "SOURCE_LITERATURE_URL": source_literature_url.strip(),
        "STATUS": "FORWARD_SPECULATIVE_ACTIVE",
        "LINKED_OFFICIAL_FILING": "PENDING_PRIMARY_DISCLOSURE"
    }
