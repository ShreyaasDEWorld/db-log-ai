from crewai.tools import tool

@tool("CMDB Lookup Tool")
def get_server_details(ci_name: str) -> str:
    return f"Server: {ci_name}, DB: PostgreSQL, Env: PROD"
