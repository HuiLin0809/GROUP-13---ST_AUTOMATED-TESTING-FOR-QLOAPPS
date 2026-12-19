import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")

BASE_URL = os.getenv("BASE_URL", "http://localhost/qloapps").rstrip("/")
IDENTITY_URL = os.getenv("IDENTITY_URL") or BASE_URL + "/identity"
# A protected identity page normally redirects a logged-out customer to Sign in.
# If not, copy the actual Sign in page URL into LOGIN_URL in .env.
LOGIN_URL = os.getenv("LOGIN_URL") or IDENTITY_URL
HEADLESS = os.getenv("HEADLESS", "0") == "1"
WAIT_SECONDS = int(os.getenv("WAIT_SECONDS", "15"))

def env(name, default=""):
    return os.getenv(name, default)

def required(name):
    value = env(name)
    if not value or value == "replace_me":
        raise RuntimeError(f"Missing required .env setting: {name}")
    return value
