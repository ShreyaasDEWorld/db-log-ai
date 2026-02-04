from crewai import Agent
from crewai.llm import LLM
from tools.servicenow_tools import update_servicenow

llm = LLM(
    model="ollama/llama3",
    base_url="http://localhost:11434"
)

communication_agent = Agent(
    role="Communication Agent",
    goal="Share findings with application team clearly",
    backstory="You write professional incident updates.",
    tools=[update_servicenow],
    llm=llm,
    verbose=True
)
