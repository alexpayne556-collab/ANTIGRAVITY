import os
import datetime
from typing import List, Dict, Any, Tuple

class DarwinianMarketEvolver:
    """
    Darwinian Market Evolution Engine (v2.0).
    
    KEY FIXES:
    1. BIRTH_FITNESS vs SURVIVAL_FITNESS:
       - BIRTH_FITNESS = credibility * (1 + runway/10): Determines initial entry into PROVISIONAL testing slots.
       - SURVIVAL_FITNESS = Realized Expectancy over actual outcomes: Kills or promotes hypotheses.
    2. INHERITANCE ON DEATH:
       - When a module dies, it logs FAILURE_MODE and INHERITED_SCREENABLE_CONSTRAINT to KILLED.md.
         Offspring inherit this constraint automatically.
    3. DISCLOSURE-RECOGNITION GAP OPTIMIZATION:
       - Optimizes for the longest gap between initial primary disclosure and market recognition
         (e.g., AXTI July 2 8-K to July 30 earnings print = 28-day lead time window).
    """

    @staticmethod
    def calculate_birth_fitness(
        source_credibility_score: float,
        cash_runway_quarters: float
    ) -> float:
        """
        Calculates BIRTH_FITNESS (Prior) before any trade outcome exists.
        """
        return round(source_credibility_score * (1.0 + (cash_runway_quarters / 10.0)), 2)

    @staticmethod
    def calculate_disclosure_recognition_gap(
        primary_disclosure_date_iso: str,
        market_recognition_date_iso: str
    ) -> int:
        """
        Calculates the lead-time gap in days between initial primary filing and market recognition.
        Captures the 'Be Early, Not Fast' edge (e.g. AXTI 28-day window).
        """
        try:
            d1 = datetime.datetime.fromisoformat(primary_disclosure_date_iso.replace("Z", "+00:00"))
            d2 = datetime.datetime.fromisoformat(market_recognition_date_iso.replace("Z", "+00:00"))
            return max(0, (d2 - d1).days)
        except ValueError:
            return 0

    @staticmethod
    def evaluate_hypothesis_birth_fitness(
        hypothesis: Dict[str, Any]
    ) -> Tuple[bool, str, Dict[str, Any]]:
        """
        Evaluates BIRTH_FITNESS prior to candidate selection.
        """
        ticker = hypothesis.get("TICKER", "UNKNOWN")
        source_credibility = hypothesis.get("SOURCE_CREDIBILITY_SCORE", 0.50)
        cash_runway_quarters = hypothesis.get("CASH_RUNWAY_QUARTERS", 4.0)
        has_active_s3_atm = hypothesis.get("HAS_ACTIVE_S3_ATM", False)
        has_primary_filing = hypothesis.get("HAS_PRIMARY_FILING", True)

        # Disqualifications
        if source_credibility == 0.0 or not has_primary_filing:
            return False, "BIRTH REJECTED: Unbacked momentum surge or unverified promo source", hypothesis

        if cash_runway_quarters < 2.0 and has_active_s3_atm:
            return False, f"BIRTH REJECTED: Dilution trap (runway {cash_runway_quarters:.2f} Qs < 2.0 with active S-3/ATM)", hypothesis

        birth_fitness = DarwinianMarketEvolver.calculate_birth_fitness(source_credibility, cash_runway_quarters)
        hypothesis["BIRTH_FITNESS"] = birth_fitness
        hypothesis["SELECTION_STATUS"] = "BIRTH_PASSED"

        return True, f"BIRTH PASSED: Prior Birth Fitness = {birth_fitness:.2f}", hypothesis

    @staticmethod
    def log_module_death_with_inheritance(
        base_dir: str,
        module_name: str,
        failure_mode: str,
        inherited_screenable_constraint: str,
        observations_count: int,
        realized_expectancy: float
    ) -> str:
        """
        INHERITANCE FIX: Logs module death to KILLED.md WITH explicit failure mode and
        inherited screenable constraint so future offspring inherit the constraint.
        """
        killed_path = os.path.join(base_dir, "KILLED.md")
        now_utc = datetime.datetime.now(datetime.timezone.utc).isoformat()

        entry = (
            f"\n## KILLED MODULE: {module_name}\n"
            f"- **Date**: {now_utc}\n"
            f"- **Observations**: {observations_count}\n"
            f"- **Realized Expectancy**: {realized_expectancy:.2f}%\n"
            f"- **Failure Mode**: {failure_mode}\n"
            f"- **INHERITED SCREENABLE CONSTRAINT**: `{inherited_screenable_constraint}`\n"
            f"- **Status**: PERMANENTLY RETIRED (Offspring must inherit constraint)\n"
            f"--------------------------------------------------\n"
        )

        with open(killed_path, "a") as f:
            f.write(entry)

        return killed_path
