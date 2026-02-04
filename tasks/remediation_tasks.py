from crewai import Task
from agents.remediation_agent import remediation_agent

remediation_task = Task(
    description="""
    Based on diagnostics and after application team approval,
    recommend whether to:
    - Kill transaction
    - Extend transaction log
    """,
    expected_output="Single recommended action with justification.",
    agent=remediation_agent
)
