# mcp_client.py
from mcp import ClientSession
from mcp.client.stdio import stdio_client

import asyncio


async def main():

    async with stdio_client(
        command="python",
        args=["mcp_server/server.py"]
    ) as streams:

        async with ClientSession(
            streams[0],
            streams[1]
        ) as session:

            await session.initialize()

            tools = await session.list_tools()

            print("\nTOOLS\n")
            print(tools)

            result = await session.call_tool(
                "jira_tickets",
                {}
            )

            print(result)


asyncio.run(main())