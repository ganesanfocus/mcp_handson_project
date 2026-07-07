# mcp_server/server.py
from mcp.server.fastmcp import FastMCP

# from mcp_server.tools.gmail_tool import (
#     get_recent_emails
# )

from mcp_server.tools.slack_tool import (
    get_channels
)

from mcp_server.tools.jira_tool import (
    get_my_tickets
)

from mcp_server.tools.weather_tool import (
    get_weather
)

mcp = FastMCP(
    "Company Assistant"
)


@mcp.tool()
def recent_emails():

    return get_recent_emails()


@mcp.tool()
def slack_channels():

    return get_channels()


@mcp.tool()
def jira_tickets():

    return get_my_tickets()


@mcp.tool()
def weather(city: str):

    return get_weather(city)


if __name__ == "__main__":
    mcp.run()