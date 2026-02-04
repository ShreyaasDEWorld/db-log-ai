from crewai import Agent
from crewai.llm import LLM




llm = LLM(
    model="gemini/gemini-1.5-flash"
)

remediation_agent = Agent(
    role="Remediation Advisor",
    goal="Recommend safest remediation for DB issues",
    backstory="You never act without approval.",
    llm=llm,
    verbose=True
)
