"""Shared configuration for all bot scripts.

Everything that is personal or secret lives in the .env file, never in the code.
This module reads .env once and exposes the values to the other scripts.
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

# Folder this file lives in - all credential files are stored next to it
PROJECT_DIR = Path(__file__).resolve().parent

# Read the .env file into the environment variables
load_dotenv(PROJECT_DIR / ".env")

# The Mastodon instance we talk to, e.g. https://techhub.social
API_BASE_URL = os.getenv("MASTODON_API_BASE_URL", "https://techhub.social")

# Name of the app as it is registered on Mastodon
APP_NAME = os.getenv("MASTODON_APP_NAME", "pyAppName")

# Login data - only needed once, when we register the app
EMAIL = os.getenv("MASTODON_EMAIL")
PASSWORD = os.getenv("MASTODON_PASSWORD")

# The two files that Mastodon.py generates for us during the registration
CLIENT_CRED_FILE = PROJECT_DIR / "pytooter_clientcred.secret"
USER_CRED_FILE = PROJECT_DIR / "pytooter_usercred.secret"


def require_user_credentials():
    """Stop with a clear message if register_app.py has not been run yet.

    Without this check the scripts would fail with a confusing file-not-found
    error deep inside the Mastodon library.
    """
    if not USER_CRED_FILE.exists():
        print(f"Credential file not found: {USER_CRED_FILE.name}")
        print("Please run 'python register_app.py' first.")
        sys.exit(1)
