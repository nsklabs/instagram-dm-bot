# Instagram DM Bot 🤖

A fun, AI-powered Instagram DM bot. It reads messages sent to your new account and replies with witty, engaging responses — always ending with a question to keep the conversation going.

---

## Project structure

```
instagram-dm-bot/
├── bot.py            ← Main entry point (run this)
├── instagram.py      ← Instagram DM polling & sending
├── ai.py             ← Claude AI reply generator
├── config.py         ← Environment variable loader
├── requirements.txt  ← Python dependencies
└── .env.example      ← Template for your credentials
```

---

## Setup

### 1. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 2. Add your credentials

```bash
cp .env.example .env
```

Then open `.env` and fill in:

| Variable              | What to put                                      |
|-----------------------|--------------------------------------------------|
| `INSTAGRAM_USERNAME`  | Username of the **new** (bot) Instagram account  |
| `INSTAGRAM_PASSWORD`  | Password of the new account                      |
| `ANTHROPIC_API_KEY`   | Your Anthropic API key from console.anthropic.com|

### 3. Run the bot

```bash
python bot.py
```

The bot will log in, save a session to `session.json`, then start polling.

---

## How it works

1. Every 15 seconds the bot checks the new account's DM inbox via `instagrapi`.
2. Any unseen inbound text message is sent to Claude with a conversation history.
3. Claude replies in a fun, casual tone and **always ends with a question**.
4. The reply is sent back via Instagram DM.
5. Conversation history is kept per user in memory — so Claude remembers context across messages.
6. Processed message IDs are saved to `seen_messages.json` so nothing gets double-replied.

---

## Customise the personality

Edit the `SYSTEM_PROMPT` in `ai.py` to change the bot's tone, focus, or style.

---

## Tips

- Use a **fresh** Instagram account for the bot — not your main one.
- Don't run it 24/7 on a VPS immediately; ease into it.
- Instagram may trigger a 2FA challenge the first login — handle it manually once.
- The `POLL_INTERVAL` can be increased (30–60s) to reduce API load.

---

## Disclaimer

This uses `instagrapi`, an unofficial Instagram client. Use responsibly and at your own risk.
