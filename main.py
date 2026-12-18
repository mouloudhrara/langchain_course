from typing import List
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain.agents.structured_output import ToolStrategy
from langchain.tools import tool
# we will use it to invoke the agent, it will be the input for the agent execution
from langchain_core.messages import HumanMessage
from langchain_tavily import TavilySearch
from pydantic import BaseModel, Field


# is used to load the env variables 
load_dotenv()

# to represent the source of the answer
class Source(BaseModel):
    """Schema for a source used by the agent"""

    url:str = Field(description="The URL of the source")

class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources"""
    answer:str = Field(description="The agent answer to the query")
    sources:List[Source] = Field(default_factory=list, description="List of sources used to generate the answer")

llm = ChatGroq(model="openai/gpt-oss-120b")
# it's already a tool
tools = [TavilySearch(max_results=3)]
agent = create_agent(model=llm, tools=tools, response_format=ToolStrategy(AgentResponse))

def main():
    print("Hello from langchain-course!")
    result= agent.invoke({"messages": HumanMessage(content= "search for 3 job positions for ai engineer using langchain in the bay area on linkedin and list their details")})
    print(result["structured_response"])

    
if __name__ == "__main__":
    main()