"""Step 1 - Register the bot app on Mastodon and store the credentials.

You only need to run this script once. It creates two files:

    pytooter_clientcred.secret   the credentials of the app itself
    pytooter_usercred.secret     the access token of the bot account

Both files are secret. They are excluded in .gitignore - never commit them.

How the login works:
Mastodon removed the simple email/password login in version 4.4.0. So we use
the OAuth2 authorization code flow instead. The script opens a page in your
browser, you approve the app there, and Mastodon shows you a code. You paste
that code back into the terminal, and the script exchanges it for an access
token. Sounds like a lot, but you only do it once.
"""

import webbrowser

from mastodon import (
    Mastodon,
    MastodonIllegalArgumentError,
    MastodonNetworkError,
    MastodonUnauthorizedError,
)

import config


def main():
    # Do not register the app a second time - that would create a new app
    # on Mastodon and make the existing credentials useless
    if config.CLIENT_CRED_FILE.exists():
        print(f"'{config.CLIENT_CRED_FILE.name}' already exists - skipping app creation.")
    else:
        # Step 1: create the app and save the client credentials
        Mastodon.create_app(
            config.APP_NAME,                          # name of your app
            api_base_url=config.API_BASE_URL,         # URL of the Mastodon instance
            scopes=config.SCOPES,                     # permissions we ask for
            redirect_uris=config.REDIRECT_URI,        # show the code in the browser
            to_file=str(config.CLIENT_CRED_FILE),     # file to store the app credentials
        )
        print(f"App registered. Client credentials saved in '{config.CLIENT_CRED_FILE.name}'.")

    # Step 2: let the user approve the app in the browser
    mastodon = Mastodon(
        client_id=str(config.CLIENT_CRED_FILE),
        api_base_url=config.API_BASE_URL,
    )

    auth_url = mastodon.auth_request_url(
        scopes=config.SCOPES,
        redirect_uris=config.REDIRECT_URI,
    )

    print()
    print("Please open this page and approve the app:")
    print(auth_url)
    print()
    webbrowser.open(auth_url)

    code = input("Paste the code from the browser here: ").strip()
    if not code:
        print("No code entered - stopping here.")
        return

    # Step 3: exchange the code for an access token and save it
    mastodon.log_in(
        code=code,
        scopes=config.SCOPES,
        redirect_uri=config.REDIRECT_URI,
        to_file=str(config.USER_CRED_FILE),
    )
    print(f"Login successful. User credentials saved in '{config.USER_CRED_FILE.name}'.")
    print("You can now run 'python test_bot.py'.")


if __name__ == "__main__":
    # Catch the typical problems and show a readable message instead of a traceback
    try:
        main()
    except MastodonUnauthorizedError:
        print("The instance refused the request. Is the app still approved in your settings?")
    except MastodonIllegalArgumentError as error:
        print(f"Login failed: {error}")
        print("Most likely the code was wrong, or it was already used once.")
        print("Just run the script again to get a fresh code.")
    except MastodonNetworkError:
        print(f"Could not reach the instance at {config.API_BASE_URL}.")
    except Exception as error:
        print(f"An unexpected error occurred: {error}")
