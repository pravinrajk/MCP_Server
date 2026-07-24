from mcp.server.fastmcp import FastMCP, Icon

icon = Icon(
    src="image/icon/user.png",
    mimeType="image/png",
)

mcp = FastMCP(name="mcp_demo",
              instructions="This is a demo mcp server created by pravin",
              website_url="www.example.com",
              icons=[icon]
              )

@mcp.tool()
def add(a:int, b:int) -> int:
    return f"The sum is {a+b} pravin's mcp tool"

@mcp.resource("greeting://{name}")
def get_greeting(name:str) -> str:
    return f"Hello {name}!"
