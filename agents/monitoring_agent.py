from crewai import Agent
from crewai.llm import LLM



llm = LLM(
    model="gemini/gemini-1.5-flash"
)

monitoring_agent = Agent(
    role="Monitoring Agent",
    goal="Verify whether the issue is resolved after action",
    backstory="You monitor systems post-fix.",
    llm=llm,
    verbose=True
)
