"""Configuration and secrets loading."""

import json
from pathlib import Path


def load_secrets() -> dict:
    """Load secrets from secrets.json file."""
    secrets_path = Path(__file__).parent.parent.parent / "secrets.json"

    if not secrets_path.exists():
        raise FileNotFoundError(
            f"secrets.json not found at {secrets_path}. "
            "Copy secrets.template.json to secrets.json and fill in your credentials."
        )

    with open(secrets_path) as f:
        secrets = json.load(f)

    required_keys = ["grok_api_key", "telegram_bot_token", "telegram_chat_id"]
    missing = [k for k in required_keys if not secrets.get(k) or secrets[k].startswith("<")]

    if missing:
        raise ValueError(f"Missing or placeholder values in secrets.json: {missing}")

    return secrets
