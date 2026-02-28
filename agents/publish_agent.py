"""
Publishing Agent — publishes the approved blog post as a public GitHub Gist.
"""

import requests
from config import GITHUB_TOKEN


def publish_to_github_gist(title: str, content: str) -> None:
    """
    Create a public GitHub Gist with the blog content.

    Uses GITHUB_TOKEN from the .env file.  If the token is not set you will
    be prompted to enter it interactively.

    Args:
        title:   Gist description and filename (without extension).
        content: Full blog post text.
    """
    token = GITHUB_TOKEN
    if not token:
        token = input("GitHub token not found in .env — enter it now: ").strip()

    # Sanitise the title for use as a filename (remove characters GitHub rejects)
    safe_title = "".join(c for c in title if c.isalnum() or c in " _-").strip()
    filename = f"{safe_title or 'blog'}.md"

    payload = {
        "description": title,
        "public": True,
        "files": {
            filename: {"content": content},
        },
    }
    headers = {"Authorization": f"token {token}"}

    response = requests.post(
        "https://api.github.com/gists",
        json=payload,
        headers=headers,
        timeout=15,
    )

    if response.status_code == 201:
        print("\n✅ Blog Published Successfully!")
        print("🔗 Public URL:", response.json()["html_url"])
    else:
        print(f"\n❌ Publishing failed ({response.status_code}):", response.text)
