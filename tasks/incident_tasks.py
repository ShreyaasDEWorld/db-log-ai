from crewai import Task
from agents.incident_agent import incident_agent

incident_task = Task(
    description="Analyze ServiceNow alert and confirm database log full issue.",
    expected_output="Confirmed PostgreSQL transaction log full incident.",
    agent=incident_agent
)
