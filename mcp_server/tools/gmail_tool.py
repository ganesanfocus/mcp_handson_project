# tools/gmail_tool.py
from services.gmail_service import GmailService

gmail_service = GmailService()


def get_recent_emails():

    return gmail_service.get_recent_emails()