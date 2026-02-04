from crewai.tools import tool

@tool("ServiceNow Update Tool")
def update_servicenow(message: str) -> str:
    return f"ServiceNow updated with message: {message}"
