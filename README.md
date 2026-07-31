# Master Catalyst Trading Engine

A 6-layer self-healing market intelligence & capital allocation engine.

## Architecture
- `engine/ingestion.py`: Multi-source data ingestion & technology foresight theses
- `engine/gating.py`: Market cap gating, cash burn math, S-3/ATM dilution filters, ATR trailing stops, sector guardrails
- `engine/classification.py`: 11-pattern taxonomy & hold horizon routing (Branches A-D)
- `engine/audit.py`: 3x daily schema validation & auto-repair
- `engine/calibration.py`: Rolling 30-day pattern win-rate evaluation & macro regime switching
- `engine/dashboard.py`: Decision card formatting & front-end JSON payload generator
- `engine/liquidity.py`: Micro-cap position sizing (10% ADV cap) & source credibility scoring
- `engine/backtest.py`: Historical trade replay & simulation engine
- `engine/alerts.py`: Multi-channel email & webhook alert formatting

## Testing
Run unit test suite: `python3 -m unittest discover -s tests -v`
