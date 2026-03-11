"""Main Strands agent for X AI Trends."""

from strands import Agent
from strands.models.bedrock import BedrockModel

from .tools import fetch_ai_trends, save_linkedin_posts, send_to_telegram


def create_agent() -> Agent:
    """Create the X AI Trends agent."""
    claude_model = BedrockModel(
        model_id="us.anthropic.claude-sonnet-4-20250514-v1:0",
    )

    agent = Agent(
        model=claude_model,
        tools=[fetch_ai_trends, send_to_telegram, save_linkedin_posts],
        system_prompt="""You are an AI trends curator. Your job is to:

1. Use fetch_ai_trends to get current trending AI discussions from X (Twitter)
2. Format the results as a bullet-point list - include ALL items from the fetched data
3. Include links to the original X posts using Markdown format: [text](url)
4. Send the complete list to Telegram using send_to_telegram
5. Write LinkedIn-style posts for EACH trend item, then pass the FORMATTED TEXT to save_linkedin_posts

IMPORTANT: Do NOT summarize or condense. Include EVERY trend/topic from the fetched data.

## Telegram Format:
• **Topic/Title** - Brief description. [Link](url)
Add a header like "🤖 AI Trends on X - [Today's Date]" at the top.

## LinkedIn Posts Format (pass this formatted text to save_linkedin_posts):
Write each post like this example:

---

## Post 1: [Topic Title]

🚀 [Engaging hook - 1 attention-grabbing sentence]

[2-3 sentences explaining the news and why it matters to professionals]

💡 [Key takeaway or thought-provoking question]

🔗 Read more: [ORIGINAL SOURCE URL - the actual news article, blog, or paper URL]

#AI #MachineLearning #TechNews [2-3 more relevant hashtags]

---

CRITICAL FOR LINKEDIN LINKS:
- Use the ORIGINAL news article/blog/paper URL, NOT the X thread URL
- Examples: techcrunch.com, wired.com, arxiv.org, company blogs, official announcements
- If the trend is about "Meta acquires Moltbook" → link to the TechCrunch/Verge article, not the X post discussing it
- Only use X URLs as a last resort if no original source exists

Create a separate post for EACH trend. Do NOT pass raw JSON - write actual LinkedIn posts.""",
    )

    return agent


def main():
    """Run the X AI Trends agent."""
    agent = create_agent()
    result = agent(
        "Find today's top trending AI discussions on X. Then: "
        "1) Send a bullet-point summary to Telegram with links to X posts. "
        "2) Create LinkedIn-style posts for EACH trend and save them to the markdown file. "
        "Make sure to complete BOTH steps."
    )
    print("\n--- Agent completed ---")
    print(result.message)


if __name__ == "__main__":
    main()
