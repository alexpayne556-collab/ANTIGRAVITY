import os
from typing import Dict, Any

def generate_repository_manifest(base_dir: str) -> Dict[str, Any]:
    """
    Generates a repository manifest for GitHub / Claude Code export.
    Verifies that all required files and documentation exist for external pulling.
    """
    engine_files = [f for f in os.listdir(os.path.join(base_dir, "engine")) if f.endswith(".py")]
    test_files = [f for f in os.listdir(os.path.join(base_dir, "tests")) if f.endswith(".py")]
    
    has_readme = os.path.exists(os.path.join(base_dir, "README.md"))
    has_requirements = os.path.exists(os.path.join(base_dir, "requirements.txt"))

    return {
        "engine_modules_count": len(engine_files),
        "engine_modules": sorted(engine_files),
        "test_modules_count": len(test_files),
        "test_modules": sorted(test_files),
        "has_readme": has_readme,
        "has_requirements": has_requirements,
        "ready_for_git_export": len(engine_files) >= 5 and len(test_files) >= 5
    }

def create_project_documentation(base_dir: str) -> None:
    """
    Creates standard README.md and requirements.txt for external Git/Claude Code export.
    """
    os.makedirs(base_dir, exist_ok=True)

    readme_path = os.path.join(base_dir, "README.md")
    requirements_path = os.path.join(base_dir, "requirements.txt")

    readme_content = (
        "# Master Catalyst Trading Engine\n\n"
        "A 6-layer self-healing market intelligence & capital allocation engine.\n\n"
        "## Architecture\n"
        "- `engine/ingestion.py`: Multi-source data ingestion & technology foresight theses\n"
        "- `engine/gating.py`: Market cap gating, cash burn math, S-3/ATM dilution filters, ATR trailing stops, sector guardrails\n"
        "- `engine/classification.py`: 11-pattern taxonomy & hold horizon routing (Branches A-D)\n"
        "- `engine/audit.py`: 3x daily schema validation & auto-repair\n"
        "- `engine/calibration.py`: Rolling 30-day pattern win-rate evaluation & macro regime switching\n"
        "- `engine/dashboard.py`: Decision card formatting & front-end JSON payload generator\n"
        "- `engine/liquidity.py`: Micro-cap position sizing (10% ADV cap) & source credibility scoring\n"
        "- `engine/backtest.py`: Historical trade replay & simulation engine\n"
        "- `engine/alerts.py`: Multi-channel email & webhook alert formatting\n\n"
        "## Testing\n"
        "Run unit test suite: `python3 -m unittest discover -s tests -v`\n"
    )

    requirements_content = "pandas>=2.0.0\nnumpy>=1.24.0\nopenpyxl>=3.1.0\nbeautifulsoup4>=4.12.0\nlxml>=4.9.0\n"

    with open(readme_path, "w") as f:
        f.write(readme_content)

    with open(requirements_path, "w") as f:
        f.write(requirements_content)
