"""
Brand Alignment Agent — scores the generated blog against brand guidelines.
"""

from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL, BRAND_GUIDELINES
from agents.writing_agent import BLOG_OUTPUT_PATH


def branding_agent() -> str:
    """
    Read the saved blog and score it against the brand voice guidelines.

    Returns:
        A plain-text report with a brand alignment score, two reasons, and
        one improvement suggestion.
    """
    with open(BLOG_OUTPUT_PATH, "r", encoding="utf-8") as f:
        blog = f.read()

    client = genai.Client(api_key=GEMINI_API_KEY)

    prompt = f"""
Compare the following blog post with the brand guidelines below.
Give plain text only — no markdown symbols.

Provide:
- Brand alignment score (1-10)
- 2 reasons for the score
- 1 concrete improvement suggestion

Brand Guidelines:
{BRAND_GUIDELINES}

Blog:
{blog}
"""
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
    )
    return response.text.strip()
