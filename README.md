# X AI Trends Agent

A Strands-based AI agent that fetches trending AI discussions from X (Twitter) using Grok's native x_search tool, formats them for multiple platforms, and distributes via Telegram and LinkedIn-ready markdown files.

## What It Does

1. **Fetches real-time AI trends** from X using Grok-4's native x_search capability
2. **Sends bullet-point summaries to Telegram** with links to original X posts
3. **Generates LinkedIn-style posts** for each trend with original source URLs (news articles, blogs, papers)

## Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   Grok-4 API    │────▶│  Claude Sonnet   │────▶│    Telegram     │
│  (x_search)     │     │  (AWS Bedrock)   │     │    LinkedIn MD  │
└─────────────────┘     └──────────────────┘     └─────────────────┘
     Fetches              Orchestrates &           Outputs
   X trends data          formats content
```

- **Grok-4** (`grok-4` via x.ai API): Fetches real-time trending data from X using native x_search tool
- **Claude Sonnet** (AWS Bedrock): Main agent that orchestrates workflow, formats summaries, and generates LinkedIn posts

## Setup

### Prerequisites

- Python 3.11+
- [UV](https://github.com/astral-sh/uv) package manager
- AWS account with Bedrock access (Claude Sonnet)
- Grok API key from x.ai
- Telegram bot

### 1. Clone and install dependencies

```bash
git clone <repo-url>
cd x-ai-trends-agent
uv sync
```

### 2. Configure secrets

Copy the template and fill in your credentials:

```bash
cp secrets.template.json secrets.json
```

Edit `secrets.json` with your values:

| Field | Where to get it |
|-------|-----------------|
| `grok_api_key` | https://console.x.ai/ - Create API key (starts with `xai-`) |
| `telegram_bot_token` | Message @BotFather on Telegram, use `/newbot` command |
| `telegram_chat_id` | Message your bot, then visit `https://api.telegram.org/bot<TOKEN>/getUpdates` |

### 3. Configure AWS credentials

Ensure your AWS credentials are configured for Bedrock access:

```bash
aws configure
# Or set AWS_PROFILE environment variable
```

Your AWS account needs access to Claude Sonnet on Bedrock in the us-east-1 region (or update the model ID in `agent.py`).

### 4. Configure LinkedIn output path (optional)

By default, LinkedIn posts are saved to `/Users/sam/samx18/00_Inbox/`. To change this, edit the `output_dir` in `src/x_ai_trends/tools/linkedin.py`.

## Usage

Run the agent:

```bash
uv run x-ai-trends
```

Or alternatively:

```bash
uv run python -m x_ai_trends.agent
```

### Output

The agent will:

1. **Fetch** today's top 5-7 trending AI discussions from X
2. **Send to Telegram**: A bullet-point summary with all trends and X post links
3. **Save LinkedIn posts**: Individual posts for each trend saved to a markdown file with:
   - Engaging hooks
   - Professional context
   - Original source URLs (news articles, not X threads)
   - Relevant hashtags

## Project Structure

```
x-ai-trends-agent/
├── pyproject.toml           # UV package configuration
├── secrets.template.json    # Template for credentials
├── secrets.json             # Your credentials (gitignored)
├── src/
│   └── x_ai_trends/
│       ├── __init__.py
│       ├── agent.py         # Main Strands agent
│       ├── config.py        # Secrets loading utility
│       └── tools/
│           ├── __init__.py
│           ├── linkedin.py  # LinkedIn post generator
│           ├── telegram.py  # Telegram messaging
│           └── x_search.py  # X search via Grok API
└── README.md
```

## Customization

### Change search scope

Edit the `from_date` and `to_date` in `src/x_ai_trends/tools/x_search.py` to adjust the time window.

### Modify output format

- **Telegram format**: Edit the system prompt in `src/x_ai_trends/agent.py`
- **LinkedIn format**: Edit the LinkedIn post template in the system prompt

### Target different influencers

Edit the list of accounts in the x_search input prompt in `src/x_ai_trends/tools/x_search.py`.

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ValidationException: model identifier is invalid` | Ensure you're using the cross-region inference profile: `us.anthropic.claude-sonnet-4-20250514-v1:0` |
| `Connection timeout on x_search` | Increase the timeout in `x_search.py` (default: 180s) |
| `secrets.json not found` | Copy `secrets.template.json` to `secrets.json` and fill in credentials |
| Telegram not receiving messages | Verify bot token and chat ID; ensure you've messaged the bot first |
