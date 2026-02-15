import os
import langchain
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

load_dotenv()
#print(os.getenv("OPENAI_API_KEY"))

mcp = FastMCP("Web Search")

@mcp.tool()
def perform_websearch(query: str) -> str:
    """
    Performs a web search for a query
    Args:
        query: the query to web search.
    """
    model = ChatOpenAI(model='gpt-4', temperature=1.5, max_completion_tokens=100)

    result = model.invoke(query)

    #print(result.content)
    return result.content

if __name__ == "__main__":
    mcp.run()