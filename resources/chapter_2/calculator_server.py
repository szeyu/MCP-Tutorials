from mcp.server.fastmcp import FastMCP

# Create our first MCP server
mcp = FastMCP("Calculator Server")

# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

if __name__ == "__main__":
    # kill the port first
    import os
    os.system("fuser -k 8000/tcp")

    # then run the server
    mcp.run(transport="streamable-http")