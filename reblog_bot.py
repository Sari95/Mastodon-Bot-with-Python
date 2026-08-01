"""Step 3 - The bot: search posts by hashtag and reshare them.

The bot reads the latest posts with a given hashtag from the public timeline
and reblogs them (a reblog is the Mastodon version of a retweet).

Run 'python register_app.py' first, otherwise the credentials are missing.
"""

from mastodon import Mastodon, MastodonAPIError, MastodonNetworkError

import config

# The hashtag the bot is looking for
HASHTAG = "datascience"

# How many posts we reshare per run.
# Mastodon allows around 300 requests per account in 5 minutes,
# so a small number keeps us far below the rate limit.
LIMIT = 3


def reblog_hashtag(hashtag=HASHTAG, limit=LIMIT):
    """Reblog the latest posts that carry the given hashtag."""
    # Connect to the API with the stored access token
    mastodon = Mastodon(
        access_token=str(config.USER_CRED_FILE),
        api_base_url=config.API_BASE_URL,
    )

    # Retrieve the latest posts with the hashtag
    posts = mastodon.timeline_hashtag(hashtag, limit=limit)

    if not posts:
        print(f"No posts found for #{hashtag}.")
        return

    for post in posts:
        # A post can already be reblogged, deleted or protected in the
        # meantime - so we handle each post on its own and keep going
        try:
            mastodon.status_reblog(post["id"])
            author = post["account"]["acct"]
            print(f"Reblogged post ID {post['id']} by @{author}")
        except MastodonAPIError as error:
            print(f"Skipped post ID {post['id']}: {error}")


if __name__ == "__main__":
    try:
        config.require_user_credentials()
        reblog_hashtag()
    except MastodonNetworkError:
        print(f"Could not reach the instance at {config.API_BASE_URL}.")
