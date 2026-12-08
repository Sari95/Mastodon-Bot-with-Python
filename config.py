"""Shared configuration for all bot scripts.

Everything that is personal or secret lives in the .env file, never in the code.
This module reads .env once and exposes the values to the other scripts.
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from mastodon import Mastodon

# Folder this file lives in - all credential files are stored next to it
PROJECT_DIR = Path(__file__).resolve().parent

# Read the .env file into the environment variables
load_dotenv(PROJECT_DIR / ".env")

# The Mastodon instance we talk to, e.g. https://techhub.social
API_BASE_URL = os.getenv("MASTODON_API_BASE_URL", "https://techhub.social")

# Name of the app as it is registered on Mastodon
APP_NAME = os.getenv("MASTODON_APP_NAME", "pyAppName")

# Optional shortcut: an access token created by hand in the Mastodon settings.
# If this is set, you do not need to run register_app.py at all.
ACCESS_TOKEN = os.getenv("MASTODON_ACCESS_TOKEN")

# The two files that Mastodon.py generates for us during the registration
CLIENT_CRED_FILE = PROJECT_DIR / "pytooter_clientcred.secret"
USER_CRED_FILE = PROJECT_DIR / "pytooter_usercred.secret"

# The permissions our bot asks for: read the timeline, publish and reblog posts
SCOPES = ["read", "write"]

# "Out of band": Mastodon shows the authorization code in the browser
# instead of sending it to a callback URL. That is what we want for a
# local script that has no web server running.
REDIRECT_URI = "urn:ietf:wg:oauth:2.0:oob"


def create_client():
    """Return a Mastodon client that is logged in as the bot account.

    Two ways to authenticate, in this order:
      1. the token file created by register_app.py
      2. MASTODON_ACCESS_TOKEN from the .env file
    """
    if USER_CRED_FILE.exists():
        return Mastodon(
            access_token=str(USER_CRED_FILE),
            api_base_url=API_BASE_URL,
        )

    if ACCESS_TOKEN:
        return Mastodon(
            access_token=ACCESS_TOKEN,
            api_base_url=API_BASE_URL,
        )

    print("No credentials found.")
    print(f"Either run 'python register_app.py', or put an access token")
    print("into MASTODON_ACCESS_TOKEN in your .env file.")
    sys.exit(1)
