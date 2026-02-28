"""
Central configuration for the Marketing AI Agent pipeline.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ── API Keys ──────────────────────────────────────────────────────────────────
GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
SERPAPI_KEY: str = os.getenv("SERPAPI_KEY", "")
GITHUB_TOKEN: str = os.getenv("GITHUB_TOKEN", "")

# ── Model ─────────────────────────────────────────────────────────────────────
GEMINI_MODEL: str = "gemini-2.5-flash"

# ── Brand Guidelines ──────────────────────────────────────────────────────────
BRAND_GUIDELINES: str = """
Brand Voice:
- Professional
- Data-driven
- Confident
- Minimal fluff
- Insightful
"""
