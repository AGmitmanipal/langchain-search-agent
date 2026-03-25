from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langchain.messages import HumanMessage
from tavily import TavilyClient
import os

load_dotenv()

tavily_client = TavilyClient(api_key=os.environ.get("TAVILY_API_KEY"))


@tool
def search(query: str)->str:
    """
    this tool should search for the query: {query}
    Args:
    query: str
    Return:
    List interesting facts for the query: {query}
    """
    print(f"Searched for the {query}")
    return tavily_client.search(query=query)

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
tools = [search]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-search-agent!")
    result = agent.invoke({"messages": HumanMessage(content="MAHE Manipal")})
    print(result)


if __name__ == "__main__":
    main()
