import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain.messages import HumanMessage
from langchain_tavily import TavilySearch
# from tavily import TavilyClient
load_dotenv()

# tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# @tool
# def search(query: str) -> str:
#    """
#    Tool that searches over internet
#    Args:
#    query: The query to search for 
#    Returns:
#    The search results
#    """
#    print(f"Searching for: {query}")
#    return tavily.search(query)

llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0)
tools = [TavilySearch(api_key=os.getenv("TAVILY_API_KEY"))]
agent = create_agent(llm, tools)


def main():
    print("Hello World")
    result = agent.invoke({"messages": [HumanMessage(content="Search for 3 job requirements for an ai engineer using langchain in the india on linkedin and list their details?")]} )
    print(result)

if __name__ == "__main__":
    main()
