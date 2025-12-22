import os
from typing import List
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain.messages import HumanMessage
from langchain_tavily import TavilySearch
load_dotenv()

class Source(BaseModel):
    """
    Schema for a source used by the agent
    """
    url:str = Field(description="The URL of the source")
    
class AgentResponse(BaseModel):  
    """
    Schema for agent response with answer and sources 
    """
    answer:str =Field(description="The agents answer to the query")
    sources:List[Source] = Field(default_factory=list, description="The sources used to answer the query")

llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0)
tools = [TavilySearch(api_key=os.getenv("TAVILY_API_KEY"))]
agent = create_agent(llm, tools,response_format=AgentResponse)


def main():
    print("Hello World")
    result = agent.invoke({"messages": [HumanMessage(content="Search for 3 job requirements for an ai engineer using langchain in the india on linkedin and list their details?")]} )
    print(result)

if __name__ == "__main__":
    main()
