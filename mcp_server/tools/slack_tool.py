# mcp_server/tools/slack_tool.py
from services.slack_service import SlackService

slack_service = SlackService()


def get_channels():

    return slack_service.get_channels()