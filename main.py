from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langchain.messages import HumanMessage
from langchain_tavily import TavilySearch
from pydantic import BaseModel, Field

import os

load_dotenv()

class Sources(BaseModel):
    """Schema for the URL of the sources"""
    url: str = Field(description="The URL of the answers")

class AgentResponse(BaseModel):
    """Schema for AI agent's response to the query"""
    response: str = Field(description="Agent's response to the query")
    sources: list[Sources] = Field(default_factory=list, description="The list of the URL's")

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)

def main():
    print("Hello from langchain-search-agent!")
    result = agent.invoke({"messages": HumanMessage(content="MAHE Manipal alumini")})
    print(result)


if __name__ == "__main__":
    main()
