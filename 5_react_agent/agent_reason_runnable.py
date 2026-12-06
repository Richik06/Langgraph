from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain.agents import create_react_agent
from langchain.tools import tool
from langchain_community.tools import TavilySearchResults
import datetime
from langchain import hub

llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0.7,
)

search_tool = TavilySearchResults(search_depth="basic")

@tool
def get_system_time(format: str = "%Y-%m-%d %H:%M:%S"):
    """Get the current system date and time in the specified format."""
    formatted_time = datetime.datetime.now().strftime(format)
    return formatted_time

tools=[search_tool, get_system_time]

react_prompt=hub.pull("hwchase17/react")

react_agent_runnable=create_react_agent(tools=tools, model=llm, prompt=react_prompt)