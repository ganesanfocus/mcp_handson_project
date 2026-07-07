import asyncio

from mcp import ClientSession
from mcp.client.stdio import stdio_client


async def main():

    async with stdio_client(
        command="python",
        args=["-m", "mcp_server.server"]
    ) as (read_stream, write_stream):

        async with ClientSession(
            read_stream,
            write_stream
        ) as session:

            await session.initialize()

            tools = await session.list_tools()

            print("TOOLS:")
            print(tools)

            result = await session.call_tool(
                "hello",
                {}
            )

            print("\nRESULT:")
            print(result)


asyncio.run(main())
 