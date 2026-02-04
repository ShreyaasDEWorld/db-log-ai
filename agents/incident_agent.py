from crewai import Agent
from crewai.llm import LLM

llm = LLM(model="gemini/gemini-1.5-flash")

incident_agent = Agent(
    role="Incident Intake Agent",
    goal="Analyze ServiceNow alert and extract database incident details",
    backstory="You are an SRE assistant specialized in incident intake.",
    llm=llm,
    verbose=True
)
