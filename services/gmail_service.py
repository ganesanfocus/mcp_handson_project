# services/gmail_service.py
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials


class GmailService:

    def get_recent_emails(self):

        creds = Credentials.from_authorized_user_file(
            "token.json"
        )

        service = build(
            "gmail",
            "v1",
            credentials=creds
        )

        result = service.users().messages().list(
            userId="me",
            maxResults=5
        ).execute()

        return result