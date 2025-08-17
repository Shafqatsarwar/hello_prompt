from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base

mcp = FastMCP(stateless_http=True, name="Hello Prompt")

@mcp.prompt(name = "greet",
            description ="A friendly greeting",
            title = "Hello Prompt")

async def hello_prompt(name:str) -> list[base.UserMessage]:
    user_message = f"Hello, {name}!"
    return [base.UserMessage(content=user_message)]

mcp_app = mcp.streamable_http_app()
