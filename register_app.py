"""Step 1 - Register the bot app on Mastodon and store the credentials.

You only need to run this script once. It creates two files:

    pytooter_clientcred.secret   the credentials of the app itself
    pytooter_usercred.secret     the access token of the bot account

Both files are secret. They are excluded in .gitignore - never commit them.

Note: this simple email/password login does not work if your account uses
two-factor authentication. In that case you need the OAuth2 flow instead.
"""

import sys

from mastodon import (
    Mastodon,
    MastodonIllegalArgumentError,
    MastodonNetworkError,
    MastodonUnauthorizedError,
)

import config


def main():
    # Make sure the .env file was filled in before we call the API
    if not config.EMAIL or not config.PASSWORD:
        print("MASTODON_EMAIL or MASTODON_PASSWORD is missing.")
        print("Copy .env.example to .env and fill in your login data.")
        sys.exit(1)

    # Do not register the app a second time - that would create a new app
    # on Mastodon and make the existing credentials useless
    if config.CLIENT_CRED_FILE.exists():
        print(f"'{config.CLIENT_CRED_FILE.name}' already exists - skipping app creation.")
    else:
        # Step 1: create the app and save the client credentials
        Mastodon.create_app(
            config.APP_NAME,                              # name of your app
            api_base_url=config.API_BASE_URL,             # URL of the Mastodon instance
            to_file=str(config.CLIENT_CRED_FILE),         # file to store the app credentials
        )
        print(f"App registered. Client credentials saved in '{config.CLIENT_CRED_FILE.name}'.")

    # Step 2: log in with the bot account and save the user credentials
    print("Logging in the user...")
    mastodon = Mastodon(
        client_id=str(config.CLIENT_CRED_FILE),
        api_base_url=config.API_BASE_URL,
    )

    mastodon.log_in(
        config.EMAIL,                                     # email of your Mastodon account
        config.PASSWORD,                                  # password of your Mastodon account
        to_file=str(config.USER_CRED_FILE),               # file to store the access token
    )
    print(f"Login successful. User credentials saved in '{config.USER_CRED_FILE.name}'.")
    print("You can now run 'python test_bot.py'.")


if __name__ == "__main__":
    # Catch the typical problems and show a readable message instead of a traceback
    try:
        main()
    except MastodonUnauthorizedError:
        print("Login failed: invalid email or password.")
        print("If your account uses two-factor authentication, use the OAuth2 flow instead.")
    except MastodonIllegalArgumentError:
        print("Login failed: check the client credentials or the base URL in your .env file.")
    except MastodonNetworkError:
        print(f"Could not reach the instance at {config.API_BASE_URL}.")
    except Exception as error:
        print(f"An unexpected error occurred: {error}")
