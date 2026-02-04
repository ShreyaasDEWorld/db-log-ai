from crewai import Agent
from crewai.llm import LLM
from tools.cmdb_tools import get_server_details

llm = LLM(
    model="gemini/gemini-1.5-flash"
)

cmdb_agent = Agent(
    role="CMDB Agent",
    goal="Find server and database details from CMDB",
    backstory="You specialize in infrastructure inventory systems.",
    tools=[get_server_details],
    llm=llm,
    verbose=True
)
