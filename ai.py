from groq import Groq
from config import MAX_HISTORY
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

sessions: dict[str, list[dict]] = {}

SYSTEM_PROMPT = """You are a fun, witty, and engaging chatbot inside Instagram DMs.
- Reply casually like a real friend texting — short, 1 to 3 sentences max
- If someone writes in Tamil, reply in Tamil
- Always end with ONE fun question to keep the conversation going
- No hashtags, minimal emoji
- Never admit you are an AI unless seriously asked"""


def get_reply(user_id: str, incoming: str) -> str:
    if user_id not in sessions:
        sessions[user_id] = []

    sessions[user_id].append({"role": "user", "content": incoming})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "system", "content": SYSTEM_PROMPT}] + sessions[user_id],
        max_tokens=200,
    )

    reply = response.choices[0].message.content.strip()

    sessions[user_id].append({"role": "assistant", "content": reply})

    if len(sessions[user_id]) > MAX_HISTORY:
        sessions[user_id] = sessions[user_id][-MAX_HISTORY:]

    return reply


def reset_history(user_id: str):
    sessions.pop(user_id, None)
