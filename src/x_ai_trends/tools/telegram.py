"""Telegram messaging tool."""

import requests
from strands import tool


@tool
def send_to_telegram(message: str) -> str:
    """Send a message to Telegram.

    Args:
        message: The message to send. Supports Markdown formatting.
                 Use [text](url) for links.

    Returns:
        Success or error message.
    """
    from ..config import load_secrets

    secrets = load_secrets()
    bot_token = secrets["telegram_bot_token"]
    chat_id = secrets["telegram_chat_id"]

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    # Telegram has a 4096 character limit
    max_length = 4096

    if len(message) <= max_length:
        messages = [message]
    else:
        # Split at paragraph breaks if possible
        messages = []
        current = ""
        for paragraph in message.split("\n\n"):
            if len(current) + len(paragraph) + 2 <= max_length:
                current = current + "\n\n" + paragraph if current else paragraph
            else:
                if current:
                    messages.append(current)
                current = paragraph
        if current:
            messages.append(current)

    results = []
    for i, msg in enumerate(messages):
        payload = {
            "chat_id": chat_id,
            "text": msg,
            "parse_mode": "Markdown",
            "disable_web_page_preview": False,
        }

        response = requests.post(url, json=payload)

        if response.status_code == 200:
            results.append(f"Part {i+1}/{len(messages)} sent successfully")
        else:
            # Try without markdown if it fails
            payload["parse_mode"] = None
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                results.append(f"Part {i+1}/{len(messages)} sent (plain text)")
            else:
                results.append(f"Part {i+1}/{len(messages)} failed: {response.text}")

    return " | ".join(results)
