from fastmcp import FastMCP

mcp = FastMCP.as_proxy("https://pijush23.fastmcp.app/mcp",
                       name = "Pijush MCP PROXY")


if __name__ == "__main__":
    mcp.run()
