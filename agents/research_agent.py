"""
Research Agent — uses SerpAPI to gather competitor data for a given topic,
then asks Gemini to analyse it for SEO keywords, content gaps, and blog angles.
"""

import requests
from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL, SERPAPI_KEY


def research_agent(topic: str) -> str:
    """
    Search top Google results for the topic and produce a structured analysis.

    Args:
        topic: The blog topic to research.

    Returns:
        A multi-line analysis string covering SEO keywords, gaps, intent, and angle.
    """
    # ── Step 1: Fetch competitor results via SerpAPI ──────────────────────────
    params = {
        "q": topic,
        "engine": "google",
        "api_key": SERPAPI_KEY,
        "num": 5,
    }
    response = requests.get("https://serpapi.com/search.json", params=params, timeout=15)
    response.raise_for_status()
    organic_results = response.json().get("organic_results", [])

    competitor_data = ""
    for item in organic_results[:5]:
        competitor_data += f"{item.get('title')} - {item.get('snippet')}\n"

    # ── Step 2: Analyse with Gemini ───────────────────────────────────────────
    client = genai.Client(api_key=GEMINI_API_KEY)

    analysis_prompt = f"""
Analyse competitor content for the blog topic: "{topic}"
Give plain text only — no markdown symbols.

Provide:
- Common SEO keywords (5)
- Content gaps (3)
- Audience intent
- Suggested blog angle

Competitor Data:
{competitor_data}
"""
    analysis = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=analysis_prompt,
    )
    return analysis.text.strip()
