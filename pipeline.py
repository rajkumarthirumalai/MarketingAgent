"""
Marketing AI Agent Pipeline — orchestrates all agents with human-in-the-loop review.
"""

from agents.trend_agent import trend_discovery_agent
from agents.research_agent import research_agent
from agents.writing_agent import writing_agent
from agents.branding_agent import branding_agent
from agents.publish_agent import publish_to_github_gist


def human_review() -> bool | str:
    """
    Ask the human to approve the blog post or provide revision feedback.

    Returns:
        True if approved, or a feedback string if rejected.
    """
    decision = input("\n🧑 Approve blog for publishing? (yes/no): ").strip().lower()
    if decision == "yes":
        print("✅ Approved for publishing.")
        return True
    else:
        feedback = input("📝 Enter improvement feedback: ").strip()
        return feedback


def run_pipeline() -> None:
    """
    Run the full autonomous marketing pipeline:

    1. Trend Discovery  → generate topic ideas
    2. Topic Selection  → human picks a topic
    3. Research         → competitor SEO analysis
    4. Writing          → generate SEO-optimised blog
    5. Brand Alignment  → score against brand guidelines
    6. Human Review     → approve or reject
    7. Publishing       → post to GitHub Gist (if approved)
    """
    print("=" * 60)
    print("   🤖 Autonomous Marketing Agent Pipeline")
    print("=" * 60)

    # ── 1. Trend Discovery ────────────────────────────────────────────────────
    topic_area = input("\nEnter a topic area (e.g. 'Microsoft Fabric'): ").strip()
    trends = trend_discovery_agent(topic_area)

    # ── 2. Topic Selection ────────────────────────────────────────────────────
    while True:
        try:
            choice = int(input("\nSelect topic number: "))
            if 1 <= choice <= len(trends):
                break
            print(f"Please enter a number between 1 and {len(trends)}.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    topic = trends[choice - 1]
    print(f"\n✅ Selected topic: {topic}")

    # ── 3. Research ───────────────────────────────────────────────────────────
    print("\n🔍 Running Research Agent...")
    research_output = research_agent(topic)
    print("\n" + research_output)

    # ── 4. Writing ────────────────────────────────────────────────────────────
    print("\n✍️  Generating Blog Post...")
    blog = writing_agent(topic, research_output)
    print("\n" + blog)

    # ── 5. Brand Alignment ────────────────────────────────────────────────────
    print("\n🎨 Checking Brand Alignment...")
    branding_output = branding_agent()
    print("\n" + branding_output)

    # ── 6. Human Review ───────────────────────────────────────────────────────
    review = human_review()

    # ── 7. Publishing ─────────────────────────────────────────────────────────
    if review is True:
        title = blog.split("\n")[0].strip()
        publish_to_github_gist(title, blog)
    else:
        print(f"\n📋 Feedback recorded: {review}")
        print("💡 Re-run the pipeline with refined inputs to generate a revised post.")

    print("\n" + "=" * 60)
    print("   🏁 Autonomous Marketing Pipeline Complete")
    print("=" * 60)
