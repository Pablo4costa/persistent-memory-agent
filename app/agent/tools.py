from datetime import datetime

tools = [
    {
        "name": "save_memory",
        "description": """Save important information about the user to long-term memory.
        Use this when the user shares relevant personal or professional context
        that should be remembered in future sessions.""",
        "input_schema": {
            "type": "object",
            "properties": {
                "content": {
                    "type": "string",
                    "description": "The information to remember about the user"
                }
            },
            "required": ["content"]
        }
    },
    {
        "name": "get_current_time",
        "description": "Returns the current date and time.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
]

async def execute_tool(tool_name: str, tool_input: dict) -> str:
    if tool_name == "get_current_time":
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return ""