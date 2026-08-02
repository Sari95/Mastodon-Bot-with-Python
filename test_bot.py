"""Step 2 - Publish a first post through the Mastodon API.

On Mastodon a post is called a "toot". This script sends one toot and prints
the link to it, so you can open it directly in the browser.

Run 'python register_app.py' first, otherwise the credentials are missing.
"""

from mastodon import MastodonAPIError, MastodonNetworkError

import config

# The text our bot publishes
MESSAGE = "Hello from my Mastodon Bot! #datascience"


def main():
    # Connect to the API - the access token is all we need, no password
    mastodon = config.create_client()

    # status_post() publishes the toot and returns the created status
    status = mastodon.status_post(MESSAGE)

    print("Toot sent.")
    print(f"Post ID: {status['id']}")
    print(f"Link:    {status['url']}")


if __name__ == "__main__":
    try:
        main()
    except MastodonNetworkError:
        print(f"Could not reach the instance at {config.API_BASE_URL}.")
    except MastodonAPIError as error:
        print(f"The API refused the request: {error}")
