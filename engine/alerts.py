from typing import Dict, Any, List

def format_gmail_alert_body(propositions: List[Dict[str, Any]]) -> str:
    """
    Formats daily proposition candidates into a clean email body ready for Gmail delivery.
    """
    if not propositions:
        return "NO HIGH-CONVICTION PROPOSITIONS FOR TODAY."

    lines = ["MASTER CATALYST TRADING ENGINE — DAILY ACTIONABLE PROPOSITIONS\n", "="*60, ""]
    for idx, prop in enumerate(propositions, 1):
        ticker = prop.get("TICKER", "N/A")
        price = prop.get("CURRENT_PRICE_VERIFIED", "0.00")
        event = prop.get("EVENT", "N/A")
        horizon = prop.get("HOLD_DESCRIPTION", "N/A")
        target = prop.get("EXPECTED_BAND", "N/A")
        falsifier = prop.get("FALSIFIER", "N/A")
        source = prop.get("SOURCE_URL", "N/A")
        
        lines.append(f"{idx}. TICKER: {ticker} (${price})")
        lines.append(f"   • Catalyst Event: {event}")
        lines.append(f"   • Hold Horizon  : {horizon}")
        lines.append(f"   • Target Band   : {target}")
        lines.append(f"   • Trailing Stop : {falsifier}")
        lines.append(f"   • Primary Source: {source}")
        lines.append("-" * 50)

    return "\n".join(lines)
