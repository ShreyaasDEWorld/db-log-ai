from dotenv import load_dotenv
load_dotenv(override=True)

from crewai import Crew
from tasks.incident_tasks import incident_task
from tasks.db_tasks import db_diagnosis_task
from tasks.remediation_tasks import remediation_task

crew = Crew(
    tasks=[
        incident_task,
        db_diagnosis_task,
        remediation_task
    ],
    verbose=True
)

result = crew.kickoff()
print(result)
