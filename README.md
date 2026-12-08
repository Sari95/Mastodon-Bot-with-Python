# Mastodon Bot in Python

A small Mastodon bot that registers itself through the API, publishes a post, and
automatically reshares the latest posts with a given hashtag.

This is the code for the Towards Data Science article
[Master Bots Before Starting with AI Agents: Simple Steps to Create a Mastodon Bot with Python](https://towardsdatascience.com/master-bots-before-starting-with-ai-agents-simple-steps-to-create-a-mastodon-bot-with-python-cce4f9ed24ee/).

Everybody talks about AI agents right now. But an agent is just the next step after a bot —
and the plumbing underneath is the same: API access, credentials, rate limits, hosting.
That makes a simple bot a good place to start.

## What it does

| File | What it does |
| --- | --- |
| `register_app.py` | Registers the app on your Mastodon instance and stores the credentials. Run once. |
| `test_bot.py` | Publishes a first post ("toot") through the API. |
| `reblog_bot.py` | Reads the latest posts with a hashtag and reshares them. |
| `config.py` | Reads the `.env` file and holds the shared settings. |

## Requirements

- Python 3.9 or newer
- An account on a Mastodon instance, for example [techhub.social](https://techhub.social)

> **Note on the login:** Mastodon removed the email/password login (the OAuth password
> grant) in version 4.4.0. Older tutorials still use `log_in(email, password)` — that
> does not work anymore and fails with
> *"Password flow is no longer supported in Mastodon 4.4.0 and later."*
> This project uses the authorization code flow instead: you approve the app once in the
> browser and paste the code back into the terminal.

## Setup

```bash
# 1. Clone the repository
git clone https://github.com/<your-user>/Mastodon-Bot.git
cd Mastodon-Bot

# 2. Create a virtual environment
python -m venv MastodonBot
MastodonBot\Scripts\activate        # Windows
# source MastodonBot/bin/activate   # macOS / Linux

# 3. Install the dependencies
pip install -r requirements.txt

# 4. Add your credentials
copy .env.example .env              # Windows
# cp .env.example .env              # macOS / Linux
```

Now open `.env` and set your instance URL and the app name.

## Run it

```bash
# Register the app - only once, creates the two .secret files.
# It opens your browser, you approve the app, and paste the code back here.
python register_app.py

# Publish a first post
python test_bot.py

# Reshare the latest 3 posts with #datascience
python reblog_bot.py
```

### Shortcut without the browser step

If you prefer, you can skip `register_app.py` completely: in Mastodon go to
**Preferences > Development > New application**, create an app with the scopes
`read` and `write`, copy its access token, and put it into `MASTODON_ACCESS_TOKEN`
in your `.env`. The other two scripts pick it up automatically.

## Security

`.env`, `pytooter_clientcred.secret` and `pytooter_usercred.secret` contain your
credentials. They are listed in `.gitignore` and must never be committed.

Your password never touches this code. The bot works with an access token, and you
can revoke that token any time under **Preferences > Account > Authorized apps**.

## Please use bots responsibly

- **Transparency:** mark your bot account as a bot. On Mastodon this is a rule on most
  instances, including techhub.social.
- **No manipulation:** a bot is not there to push an opinion.
- **Respect the platform:** follow the rules of your instance and stay inside the API limits.
- **Data protection:** do not store data you do not need.

## Ideas to extend it

- Store the IDs of posts you already reshared, so nothing is shared twice
- Write the results into a log file instead of printing them
- Filter out posts below a certain number of favourites
- Run it on a schedule: Task Scheduler on Windows, cron on macOS and Linux
- Host it on AWS, Google Cloud or Heroku instead of running it locally

## Where can you continue learning?

- [Mastodon — Getting started with the API](https://docs.joinmastodon.org/client/intro/)
- [GitHub — Mastodon.py package](https://github.com/halcy/Mastodon.py)
- [Wikipedia — Mastodon (social network)](https://en.wikipedia.org/wiki/Mastodon_(social_network))
