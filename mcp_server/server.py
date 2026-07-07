from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Test Server")


@mcp.tool()
def hello():
    return "Hello MCP"


if __name__ == "__main__":
    mcp.run()