# services/jira_service.py
from jira import JIRA
from config.settings import *


class JiraService:

    def get_my_tickets(self):

        jira = JIRA(
            server=JIRA_URL,
            basic_auth=(
                JIRA_EMAIL,
                JIRA_API_TOKEN
            )
        )

        issues = jira.search_issues(
            "assignee=currentUser()"
        )

        return [
            {
                "key": issue.key,
                "summary": issue.fields.summary
            }
            for issue in issues
        ]