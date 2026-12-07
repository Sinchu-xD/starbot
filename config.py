from __future__ import annotations

import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    bot_token: str
    owner_ids: tuple[int, ...]
    db_path: str = "bot_data.db"
    mongo_uri: str = ""
    mongo_db_name: str = "starbot"
    expiry_check_interval_seconds: int = 300


DEFAULT_PLANS = (
    ("1d", "⚡ 1 Day Pass", 1, 10, 1, 1),
    ("7d", "🔥 7 Days Pass", 7, 50, 1, 2),
    ("15d", "💎 15 Days Pass", 15, 90, 1, 3),
    ("30d", "👑 30 Days Pass", 30, 150, 1, 4),
    ("lifetime", "♾️ Lifetime Access", None, 500, 1, 5),
)

DEFAULT_WELCOME_TEXT = (
    "👋 <b>Welcome!</b>\n\n"
    "Unlock exclusive VIP access using <b>Telegram Stars ⭐</b>.\n"
    "Choose a plan below to get instant access!"
)

DEFAULT_HELP_TEXT = (
    "❓ <b>How It Works</b>\n\n"
    "1️⃣ Tap <b>⭐ Buy Access</b> and choose a plan (1 Day, 7 Days, 15 Days, 30 Days, or Lifetime).\n"
    "2️⃣ Pay securely in 1 tap using <b>Telegram Stars ⭐</b>.\n"
    "3️⃣ Your unlocked content / VIP invite is delivered instantly!\n\n"
    "Use <b>🔐 My Access</b> anytime to view your subscription status or re-open your unlocked content."
)


def parse_owner_ids(raw: str) -> tuple[int, ...]:
    ids: list[int] = []
    for part in (raw or "").replace(";", ",").split(","):
        part = part.strip()
        if not part:
            continue
        try:
            ids.append(int(part))
        except ValueError as exc:
            raise ValueError(f"Invalid OWNER_ID value: {part!r}") from exc
    return tuple(dict.fromkeys(ids))


def load_config() -> Config:
    bot_token = os.getenv("BOT_TOKEN", "").strip()
    owner_raw = os.getenv("OWNER_ID", os.getenv("OWNER_IDS", "")).strip()
    mongo_uri = os.getenv("MONGO_URI", "").strip()
    mongo_db_name = os.getenv("MONGO_DB_NAME", "starbot").strip() or "starbot"
    db_path = os.getenv("DB_PATH", "bot_data.db").strip() or "bot_data.db"
    interval_raw = os.getenv("EXPIRY_CHECK_INTERVAL", "300").strip()
    try:
        interval = max(30, int(interval_raw))
    except ValueError:
        interval = 300

    return Config(
        bot_token=bot_token,
        owner_ids=parse_owner_ids(owner_raw),
        db_path=db_path,
        mongo_uri=mongo_uri,
        mongo_db_name=mongo_db_name,
        expiry_check_interval_seconds=interval,
    )
