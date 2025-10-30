#!/usr/bin/env python3
import sys
from google.adk import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters
from config.get_config import cfg

root_agent = Agent(
    model=LiteLlm(model=f'ollama_chat/{cfg.MODEL.NAME}'),
    name="system_administration",
    description="An experienced system administrator managing a file system",
    instruction="""You are a system administrator AI assistant. Use the available tools to answer user questions about the file system.

When a user asks about files or directories:
1. Use list_directory to see what files exist
2. Use get_file_content to read file contents
3. Provide clear, helpful responses based on the actual data

Always use the tools to get accurate, real-time information from the filesystem.""",
    tools=[
        McpToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command=sys.executable,
                    args=[cfg.MCP.PATH],
                ),
            ),
        )
    ],
)
