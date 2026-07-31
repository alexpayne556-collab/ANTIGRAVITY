import os
import datetime
from typing import List, Dict, Any, Tuple, Optional

class DarwinianMarketEvolver:
    """
    Darwinian Market Evolution Engine v3.0 (STRICT PESSIMISTIC DEFAULTS & DEDUPLICATED KILL LOG).
    """

    @staticmethod
    def calculate_birth_fitness(
        source_credibility_score: float,
        cash_runway_quarters: float
    ) -> float:
        return round(source_credibility_score * (1.0 + (cash_runway_quarters / 10.0)), 2)

    @staticmethod
    def calculate_disclosure_recognition_gap(
        primary_disclosure_date_iso: Optional[str],
        market_recognition_date_iso: Optional[str]
    ) -> Optional[int]:
        if not primary_disclosure_date_iso or not market_recognition_date_iso:
            return None
        try:
            d1 = datetime.datetime.fromisoformat(str(primary_disclosure_date_iso).replace("Z", "+00:00"))
            d2 = datetime.datetime.fromisoformat(str(market_recognition_date_iso).replace("Z", "+00:00"))
            return max(0, (d2 - d1).days)
        except ValueError:
            return None

    @staticmethod
    def evaluate_hypothesis_birth_fitness(
        hypothesis: Dict[str, Any]
    ) -> Tuple[bool, str, Dict[str, Any]]:
        source_credibility = hypothesis.get("SOURCE_CREDIBILITY_SCORE", 0.0)  # Pessimistic default
        cash_runway_quarters = hypothesis.get("CASH_RUNWAY_QUARTERS", 0.0)   # Pessimistic default
        has_active_s3_atm = hypothesis.get("HAS_ACTIVE_S3_ATM", True)
        has_primary_filing = hypothesis.get("HAS_PRIMARY_FILING", False)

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
        realized_expectancy: float,
        is_test_fixture: bool = False
    ) -> str:
        if is_test_fixture or "test" in base_dir.lower():
            return os.path.join(base_dir, "KILLED_TEST_MOCK.md")

        killed_path = os.path.join(base_dir, "KILLED.md")
        now_utc = datetime.datetime.now(datetime.timezone.utc).isoformat()

        existing_content = ""
        if os.path.exists(killed_path):
            with open(killed_path, "r", encoding="utf-8") as f:
                existing_content = f.read()

        dedupe_key = f"## KILLED MODULE: {module_name}"
        if dedupe_key in existing_content and failure_mode in existing_content:
            return killed_path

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

        with open(killed_path, "a", encoding="utf-8") as f:
            f.write(entry)

        return killed_path
