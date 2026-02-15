from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weathermcp")

@mcp.tool()
def get_weather(location:str)->str:
    '''
    tell about the wether
    
    '''

    return "The Weather is hot and dry"

print("Hello World in MCP")


if __name__ == "__main__":
    mcp.run()