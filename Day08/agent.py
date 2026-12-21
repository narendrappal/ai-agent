import asyncio
import os

from dotenv import load_dotenv
from openai import OpenAI

from mcp_client import (
    connect,
    disconnect,
    discover_tools,
    execute_tool,
)

# Load configuration
load_dotenv()

# Create AI client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)


# Build Tool Descriptions
def build_tool_descriptions(tools):
    descriptions = ""
    for tool in tools:
        descriptions += f"""
Tool:
{tool.name}

Description:
{tool.description}
----------------------------
"""
    return descriptions


def planner(user_request, tools):
    tool_descriptions = build_tool_descriptions(tools)

    prompt = f"""
You are an AI Planner.

Available Tools

{tool_descriptions}

Instructions

1. Select the best tool.
2. Reply ONLY with the tool name.
3. Do not explain.

User Request

{user_request}
"""

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    tool_name = response.choices[0].message.content
    return tool_name.strip()


async def main():
    # Step 1: Connect to the MCP Server.
    mcp_client = await connect()
    try:
        # Step 2: Discover all available tools.
        tools = await discover_tools(mcp_client)

        print()
        print("Available Tools")
        print("----------------")

        for tool in tools:
            print(tool.name)
        print()

        # Step 3: Planner selects the best tool for the user request.
        user_request = input("User : ")

        tool_name = planner(user_request, tools)

        print()
        print("Planner Selected:", tool_name)
    finally:
        await disconnect(mcp_client)


if __name__ == "__main__":
    asyncio.run(main())
