"""
Entry point for the Marketing AI Agent.
"""

import sys
from config import GEMINI_API_KEY, SERPAPI_KEY


def _check_config() -> None:
    """Validate that required API keys are present before starting."""
    missing = []
    if not GEMINI_API_KEY:
        missing.append("GEMINI_API_KEY")
    if not SERPAPI_KEY:
        missing.append("SERPAPI_KEY")

    if missing:
        print("❌ Missing required environment variables:", ", ".join(missing))
        print("   Copy .env.example to .env and fill in your API keys.")
        sys.exit(1)


if __name__ == "__main__":
    _check_config()

    from pipeline import run_pipeline
    run_pipeline()
