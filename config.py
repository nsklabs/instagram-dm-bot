import os
from dotenv import load_dotenv

load_dotenv()

INSTAGRAM_USERNAME = os.getenv("INSTAGRAM_USERNAME")
INSTAGRAM_PASSWORD = os.getenv("INSTAGRAM_PASSWORD")
GROQ_API_KEY       = os.getenv("GROQ_API_KEY")
POLL_INTERVAL      = int(os.getenv("POLL_INTERVAL", 15))
MAX_HISTORY        = int(os.getenv("MAX_HISTORY", 20))

if not all([INSTAGRAM_USERNAME, INSTAGRAM_PASSWORD, GROQ_API_KEY]):
    raise EnvironmentError(
        "Missing credentials! Make sure .env has INSTAGRAM_USERNAME, INSTAGRAM_PASSWORD and GROQ_API_KEY"
    )
