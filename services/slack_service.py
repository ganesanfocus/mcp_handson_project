# services/slack_service.py
from slack_sdk import WebClient
from config.settings import SLACK_TOKEN


class SlackService:

    def get_channels(self):

        client = WebClient(
            token=SLACK_TOKEN
        )

        response = client.conversations_list()

        return response["channels"]
    
# sigin token: b1c46c89a3386abc132ff2f3ce7f84c6
# verificaton token: LTuUBEw3S0OsiTJdyZjNX5iC