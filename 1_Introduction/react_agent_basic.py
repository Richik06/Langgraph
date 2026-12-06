
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_community.tools import TavilySearchResults
import datetime

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
)

search_tool = TavilySearchResults(search_depth="basic")

@tool
def get_system_time(format: str = "%Y-%m-%d %H:%M:%S"):
    """Get the current system date and time in the specified format."""
    formatted_time = datetime.datetime.now().strftime(format)
    return formatted_time

agent = create_agent(
    model=llm,
    tools=[search_tool,get_system_time],
    system_prompt="You are a helpful assistant."
)

result=agent.invoke({
    "messages": [
        {"role": "user", "content": "When was SpaceX last launch and how many days ago from this instant?"}
    ]
})
print(result["messages"][-1].content)


