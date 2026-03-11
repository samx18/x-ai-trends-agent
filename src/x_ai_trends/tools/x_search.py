"""X/Twitter search tool using Grok API with native x_search tool."""

import requests
from datetime import date
from strands import tool


@tool
def fetch_ai_trends() -> str:
    """Fetch trending AI discussions from X (Twitter) using Grok's x_search tool.

    Uses the Grok API's native x_search capability for real-time X data access.
    Limited to posts from today only.

    Returns:
        Raw trending AI data from X with post URLs and citations.
    """
    from ..config import load_secrets

    secrets = load_secrets()
    today = date.today().isoformat()

    url = "https://api.x.ai/v1/responses"
    headers = {
        "Authorization": f"Bearer {secrets['grok_api_key']}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": "grok-4",
        "tools": [
            {
                "type": "x_search",
                "x_search": {
                    "from_date": today,
                    "to_date": today,
                    "enable_image_understanding": False,
                    "enable_video_understanding": False,
                },
            }
        ],
        "input": f"""Find the top 5-7 trending AI discussions on X from TODAY ({today}) only.

Focus on:
1. AI researchers and influencers (e.g., @ylecun, @karpathy, @sama, @AnthropicAI, @OpenAI, @xaborajeff, @AravSrinivas, @bindureddy, @AndrewYNg)
2. High engagement posts (likes, retweets, replies)
3. Recent AI research papers and announcements
4. Hot debates and discussions about AI
5. New AI product launches or demos

For each trend, include:
- The topic/theme
- Key accounts discussing it
- Engagement metrics if available
- Direct X post URL (format: https://x.com/username/status/...)
- CRITICAL: Find the ORIGINAL SOURCE URL - the actual news article, blog post, press release, or paper being discussed. Look for links shared in tweets, or search for the original announcement. Examples:
  - If discussing a TechCrunch article, provide the techcrunch.com URL
  - If discussing a company announcement, provide the company blog/newsroom URL
  - If discussing a research paper, provide the arxiv.org or official paper URL
  - If discussing a product launch, provide the official product page URL

Return structured data with X thread URLs AND original source URLs (news articles, blogs, papers).""",
    }

    response = requests.post(url, headers=headers, json=payload, timeout=180)

    if response.status_code != 200:
        return f"Error fetching X trends: {response.status_code} - {response.text}"

    data = response.json()

    # Extract the output text from the response
    output_text = ""
    citations = []

    if "output" in data:
        for item in data["output"]:
            if item.get("type") == "message":
                for content in item.get("content", []):
                    if content.get("type") == "output_text":
                        output_text = content.get("text", "")
                        citations = content.get("citations", [])

    # Format citations as clickable links
    citation_links = []
    for citation in citations:
        if "url" in citation:
            citation_links.append(citation["url"])

    result = output_text
    if citation_links:
        result += "\n\n**Source URLs:**\n" + "\n".join(citation_links)

    return result
