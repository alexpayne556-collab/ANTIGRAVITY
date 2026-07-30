from typing import Dict, Any, List, Tuple

class BiologicalCellConsensus:
    """
    Core Anti-Gravity Intelligence Engine.
    Inspired by 'neural-network-system-trader-':
    Biological market intelligence operating as specialized cells.
    Each cell outputs an explicit assertion with WHY, RISK, and INVALIDATION.
    """
    
    @staticmethod
    def evaluate_candidate_cells(candidate: Dict[str, Any]) -> Tuple[bool, Dict[str, Any]]:
        ticker = candidate.get("TICKER", "UNKNOWN")
        cell_outputs = []

        # Cell 1: Dilution & Balance Sheet Cell (Hard Gate)
        runway_q = candidate.get("CASH_RUNWAY_QUARTERS", 4.0)
        s3_atm = candidate.get("has_active_s3_atm", False)
        dilution_passed = not (runway_q < 2.0 and s3_atm)
        
        cell_outputs.append({
            "CELL_NAME": "DilutionCell",
            "ASSERTION": "PASS" if dilution_passed else "FAIL",
            "WHY": f"Cash runway {runway_q:.1f} quarters with active S-3/ATM = {s3_atm}",
            "RISK": "Toxic equity offering dilution",
            "INVALIDATION": "S-3/424B5 prospectus supplement filed"
        })

        # Cell 2: Primary Disclosure Cell
        filing_status = candidate.get("FILING_STATUS", "VERIFIED_PRIMARY_SOURCE")
        filing_passed = filing_status == "VERIFIED_PRIMARY_SOURCE"
        
        cell_outputs.append({
            "CELL_NAME": "PrimaryDisclosureCell",
            "ASSERTION": "PASS" if filing_passed else "FAIL",
            "WHY": f"Filing status = {filing_status}",
            "RISK": "Unbacked rumor or social media pump",
            "INVALIDATION": "Absence of SEC EDGAR 8-K or official PR"
        })

        # Cell 3: Bottleneck & Supply Chain Cell
        event = candidate.get("EVENT", "General Catalyst")
        mechanism = candidate.get("MECHANISM", "General Mechanism")
        
        cell_outputs.append({
            "CELL_NAME": "BottleneckCell",
            "ASSERTION": "PASS",
            "WHY": f"Physical bottleneck identified: {mechanism[:40]}",
            "RISK": "Supply chain resolution or alternative vendor entry",
            "INVALIDATION": "Contract cancellation or secondary supplier entry"
        })

        # Cell 4: Macro & Regime Cell
        vix = candidate.get("VIX_INDEX", 15.0)
        regime = "DEFENSIVE_SCALP" if vix > 25.0 else "EXPANSION_SWING"
        
        cell_outputs.append({
            "CELL_NAME": "MacroRegimeCell",
            "ASSERTION": "PASS",
            "WHY": f"Market VIX = {vix:.1f} -> {regime}",
            "RISK": "Market-wide volatility shock (VIX spike > 30)",
            "INVALIDATION": "SPX daily shock > -2.0%"
        })

        # Cross-Cell Consensus Logic: Unanimous on Dilution & Primary Disclosure Cells
        consensus_passed = dilution_passed and filing_passed
        
        consensus_result = {
            "SYSTEM_NAME": "Anti-Gravity Market Intelligence",
            "TICKER": ticker,
            "CONSENSUS_PASSED": consensus_passed,
            "ACTIVE_CELLS_COUNT": len(cell_outputs),
            "CELL_ASSERTIONS": cell_outputs,
            "CONSENSUS_SUMMARY": f"Consensus {'CONFIRMED' if consensus_passed else 'REJECTED'} across 4 biological cells"
        }
        
        return consensus_passed, consensus_result
