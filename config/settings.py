import os
from dotenv import load_dotenv

_=load_dotenv()


GMAIL_CREDENTIAL_FILE = "credentials.json"

SLACK_TOKEN = os.getenv("BOT_USER_TOKEN")

JIRA_URL="https://ganesanja.atlassian.net"

JIRA_EMAIL="ganesanja@gmail.com"

JIRA_API_TOKEN=os.getenv("JIRA_API_TOKEN")

WEATHER_API_KEY=os.getenv("WEATHER_API_KEY")