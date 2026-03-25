from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langchain.messages import HumanMessage
from langchain_tavily import TavilySearch

import os

load_dotenv()


llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-search-agent!")
    result = agent.invoke({"messages": HumanMessage(content="MAHE Manipal alumini")})
    print(result)


if __name__ == "__main__":
    main()
