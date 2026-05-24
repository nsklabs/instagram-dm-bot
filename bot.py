import time
import signal
import sys
from config import INSTAGRAM_USERNAME, INSTAGRAM_PASSWORD, POLL_INTERVAL
from instagram import build_client, get_new_messages, send_reply, load_seen, save_seen
from ai import get_reply


def handle_exit(sig, frame):
    print("\n👋  Bot stopped. Bye!")
    sys.exit(0)


def run():
    signal.signal(signal.SIGINT, handle_exit)
    signal.signal(signal.SIGTERM, handle_exit)

    print("━" * 48)
    print("  Instagram DM Bot  🤖")
    print("━" * 48)

    cl = build_client(INSTAGRAM_USERNAME, INSTAGRAM_PASSWORD)
    seen = load_seen()

    print(f"📡  Polling every {POLL_INTERVAL}s — press Ctrl+C to stop\n")

    while True:
        try:
            new_msgs = get_new_messages(cl, seen)

            for msg in new_msgs:
                user_id   = msg["user_id"]
                thread_id = msg["thread_id"]
                text      = msg["text"]
                msg_id    = msg["msg_id"]

                seen.add(msg_id)
                save_seen(seen)

                print(f"📩  [{user_id}] {text}")

                try:
                    reply = get_reply(user_id, text)
                    send_reply(cl, thread_id, reply)
                    print(f"🤖  Replied → {reply}\n")
                except Exception as ai_err:
                    print(f"❌  Error: {ai_err}\n")

                time.sleep(5)

        except KeyboardInterrupt:
            handle_exit(None, None)
        except Exception as e:
            print(f"⚠️   Error: {e}")

        time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    run()