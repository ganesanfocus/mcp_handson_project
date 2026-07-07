from services.jira_service import JiraService

jira_service = JiraService()


def get_my_tickets():

    return jira_service.get_my_tickets()