from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain.tools import tool
# we will use it to invoke the agent, it will be the input for the agent execution
from langchain_core.messages import HumanMessage
from tavily import TavilyClient



# is used to load the env variables 
load_dotenv()

tavily = TavilyClient()

@tool
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        The search result
    """
    print(f"Searching for {query}")
    return tavily.search(query=query)

llm = ChatGroq(model="openai/gpt-oss-120b")
tools = [search]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-course!")
    result= agent.invoke({"messages": HumanMessage(content= "What is the wheather in Casablanca?")})
    print(result)

    
if __name__ == "__main__":
    main()