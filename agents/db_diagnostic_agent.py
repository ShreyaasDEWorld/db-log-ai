from crewai import Agent
from crewai.llm import LLM
from tools.postgres_tools import postgres_diagnostics

llm = LLM(
    model="gemini/gemini-1.5-flash"
)


db_diagnostic_agent = Agent(
    role="PostgreSQL Diagnostic Agent",
    goal="""
    Identify the root cause of PostgreSQL transaction log full issues
    using structured diagnostic checks.
    """,
    backstory="""
    You are a senior PostgreSQL DBA.
    You always check:
    1) Long running transactions
    2) Idle-in-transaction sessions
    3) Blocking sessions
    4) Replication slot WAL retention
    """,
    tools=[postgres_diagnostics],
    llm=llm,
    verbose=True
)
