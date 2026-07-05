"""
Tool definitions and execution for the agent
"""

import json


def get_tools():
    """Return list of available tools."""
    return [
        # TODO: Add your tools here
        # Example:
        # {
        #     "name": "tool_name",
        #     "description": "What this tool does",
        #     "input_schema": {
        #         "type": "object",
        #         "properties": {
        #             "param": {"type": "string", "description": "..."}
        #         },
        #         "required": ["param"]
        #     }
        # }
    ]


def execute_tool(tool_name: str, tool_input: dict) -> str:
    """Execute a tool and return result."""
    # TODO: Implement tool execution
    # Handle each tool name and return result as JSON

    return json.dumps({"error": f"Tool {tool_name} not implemented"})