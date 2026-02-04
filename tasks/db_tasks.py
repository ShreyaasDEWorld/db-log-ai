from crewai import Task
from agents.db_diagnostic_agent import db_diagnostic_agent

db_diagnosis_task = Task(
    description="""
    Perform PostgreSQL diagnostics by running:
    - long_running_txns
    - idle_in_txn
    - blocking_sessions
    - replication_slots

    Determine the MOST LIKELY root cause
    and identify culprit PID if applicable.
    """,
    expected_output="""
    Root cause summary including:
    - Cause type
    - Evidence
    - Suspected PID (if any)
    """,
    agent=db_diagnostic_agent
)
