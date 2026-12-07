# starbot

A fully button-based Telegram Stars (`XTR`) subscription & unlock bot with an Owner Dashboard.

## Features
- **100% Button-Based UX**: Inline keyboard navigation for users and owners.
- **5 Built-in Plans**: `1 Day`, `7 Days`, `15 Days`, `30 Days`, and `Lifetime`.
- **Telegram Stars (`XTR`) Native Checkout**: 1-tap Stars invoices (`currency="XTR"`, `provider_token=""`), pre-checkout validation, idempotent payment recording, and instant delivery.
- **Owner Dashboard (`/owner` or main menu button for Owner ID)**:
  - Set Star price for each plan (quick preset buttons or custom integer input), enable/disable plans, add custom plans, and add plan notes.
  - Configure what gets unlocked:
    - **VIP Channel / Group**: Automatically generates a 1-time personal invite link on purchase and automatically removes expired users when timed plans end.
    - **Secret Content / Links / Media**: Text, links, photo, video, document, or audio delivered immediately after purchase (and accessible anytime via **My Access** while active).
  - **Custom Buttons Manager**: Add extra URL link buttons or custom message/media buttons to the Main Menu, plus extra URL buttons on unlocked VIP delivery messages.
  - **Live Bot Balance & Refund**: View Telegram Stars balance, recent transactions, and refund Star payments directly from the dashboard.
  - **Targeted Broadcast**: Broadcast text/links/media to All Users, Active VIPs Only, or Free/Expired Users.
  - **Portable Persistence**: Supports **MongoDB (`MONGO_URI`)** for permanent cloud data across server migrations (with automatic local SQLite fallback if `MONGO_URI` is unset).
  - View revenue & subscriber stats, manually grant/revoke access, and customize welcome/help messages.

## Quick Start
```bash
git clone https://github.com/Sinchu-xD/starbot.git
cd starbot
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
cp .env.example .env
# Edit .env and set BOT_TOKEN, OWNER_ID, and MONGO_URI
./venv/bin/python bot.py
```
