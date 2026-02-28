"""
Trend Discovery Agent — generates trending blog topic ideas using Gemini.
"""

from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL


def trend_discovery_agent(topic_area: str) -> list[str]:
    """
    Generate 5 trending blog topics for the given topic area.

    Args:
        topic_area: The broad subject area to explore (e.g. "AI in healthcare").

    Returns:
        A list of topic strings.
    """
    client = genai.Client(api_key=GEMINI_API_KEY)

    prompt = f"""
Generate 5 trending blog topics related to {topic_area}.

Rules:
- Keep topics clear and specific.
- No markdown symbols.
- No bullet characters.
- Return one topic per line only.
"""
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
    )

    trends = [t.strip() for t in response.text.strip().split("\n") if t.strip()]

    print("\n📈 Trending Topics:")
    for i, t in enumerate(trends, 1):
        print(f"  {i}. {t}")

    return trends
