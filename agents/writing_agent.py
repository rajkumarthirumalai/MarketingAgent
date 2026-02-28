"""
SEO Writing Agent — generates a fully structured, SEO-optimised blog post.
"""

from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL

BLOG_OUTPUT_PATH = "blog.txt"


def writing_agent(topic: str, research_output: str) -> str:
    """
    Write an SEO-optimised blog post based on the topic and research insights.

    Saves the result to blog.txt and returns the content as a string.

    Args:
        topic:           The blog topic.
        research_output: Structured research insights from the research agent.

    Returns:
        The full blog post as a plain-text string.
    """
    client = genai.Client(api_key=GEMINI_API_KEY)

    prompt = f"""
Write a high-quality, SEO-optimised blog post.

Include:
- Title (first line)
- Meta description (second line)
- 4 clear headings
- A strong Call-to-Action (CTA) at the end
- Keywords used naturally throughout
- No markdown symbols

Topic: {topic}

Research Insights:
{research_output}
"""
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
    )
    blog = response.text.strip()

    with open(BLOG_OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(blog)

    print(f"\n💾 Blog saved to {BLOG_OUTPUT_PATH}")
    return blog
