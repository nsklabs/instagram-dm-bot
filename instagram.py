import json
import os
from pathlib import Path
from instagrapi import Client
from instagrapi.exceptions import LoginRequired

SESSION_FILE = Path("session.json")


def build_client(username: str, password: str) -> Client:
    cl = Client()
    cl.delay_range = [2, 5]

    if SESSION_FILE.exists():
        try:
            cl.load_settings(SESSION_FILE)
            cl.login_by_sessionid(os.getenv("INSTAGRAM_SESSION_ID"))
            print("✅  Session reloaded")
            print(f"🤖  Bot user ID: {cl.user_id}")
            return cl
        except Exception:
            print("⚠️   Session expired — logging in fresh")
            SESSION_FILE.unlink(missing_ok=True)

    cl.login_by_sessionid(os.getenv("INSTAGRAM_SESSION_ID"))
    cl.dump_settings(SESSION_FILE)
    print(f"✅  Logged in as @{username}")
    print(f"🤖  Bot user ID: {cl.user_id}")
    return cl


def get_new_messages(cl: Client, seen: set[str]) -> list[dict]:
    """
    Only returns a message if:
    1. Message is from another person — NOT the bot itself
    2. Bot has NOT already replied after that message
    3. Message has not been seen before
    """
    new = []
    bot_id = cl.user_id  # Bot's own user ID — never reply to this
    threads = cl.direct_threads(amount=20)

    for thread in threads:
        if not thread.messages:
            continue

        messages = thread.messages  # Most recent first

        # Find the latest message from the OTHER person (not the bot)
        other_msg = None
        for msg in messages:
            if str(msg.user_id) != str(bot_id):
                other_msg = msg
                break

        # No message from other person found
        if other_msg is None:
            continue

        # Skip if already processed
        if str(other_msg.id) in seen:
            continue

        # Skip non-text messages (likes, reels, stickers, voice notes)
        if other_msg.item_type != "text":
            seen.add(str(other_msg.id))
            continue

        # If the most recent message in thread is from the BOT — already replied, skip
        if str(messages[0].user_id) == str(bot_id):
            seen.add(str(other_msg.id))
            continue

        new.append({
            "thread_id": str(thread.id),
            "user_id":   str(other_msg.user_id),
            "text":      other_msg.text,
            "msg_id":    str(other_msg.id),
        })

    return new


def send_reply(cl: Client, thread_id: str, text: str) -> None:
    cl.direct_send(text, thread_ids=[thread_id])


SEEN_FILE = Path("seen_messages.json")


def load_seen() -> set[str]:
    if SEEN_FILE.exists():
        return set(json.loads(SEEN_FILE.read_text()))
    return set()


def save_seen(seen: set[str]) -> None:
    SEEN_FILE.write_text(json.dumps(list(seen)))