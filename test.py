
import asyncio
import os

from fastmcp import Client
from fastmcp.client.auth import BearerAuth

SERVER_URL = "http://127.0.0.1:8000/mcp"


async def main():
    token = os.environ.get("MCP_AUTH_TOKEN")

    if not token:
        raise RuntimeError(
            "MCP_AUTH_TOKEN environment variable is missing"
        )

    async with Client(
        SERVER_URL,
        auth=BearerAuth(token)
    ) as client:

        print("Connected to authenticated MCP server!")

        # Get available tools
        tools = await client.list_tools()

        print("\nAvailable tools:")
        for tool in tools:
            print(f"- {tool.name}")

        # Test the bash tool
        result = await client.call_tool(
            "bash",
            {"command": "echo Hello from authenticated MCP!"}
        )

        print("\nTool result:")
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
