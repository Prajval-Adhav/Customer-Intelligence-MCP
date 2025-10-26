from mcp.server.fastmcp import FastMCP  
import requests

mcp = FastMCP("CRM-API", stateless_http=False)


@mcp.tool(description="get all users from CRM database")
def get_all_users():
    """Use this tool to fetch all users from the CRM database.

    Returns:
        Any: Parsed JSON response from the API on success, or a dict with an "error" key on failure.
    """
    url = "https://customer-intelligence-api.onrender.com/users/"
    try:
        headers = {"Accept": "application/json", "Content-Type": "application/json"}
        resp = requests.get(url, timeout=10, headers=headers)
        resp.raise_for_status()
        return resp.json()
    
    except Exception as exc:
        # Return structured error information so callers can handle it.
        return {"error": str(exc)}


@mcp.tool(description="get all leads from CRM database")
def get_all_leads():
    """Use this tool to fetch all leads from the CRM database.

    Returns:
        Any: Parsed JSON response from the API on success, or a dict with an "error" key on failure.
    """
    url = "https://customer-intelligence-api.onrender.com/leads/"
    try:
        headers = {"Accept": "application/json", "Content-Type": "application/json"}
        resp = requests.get(url, timeout=10, headers=headers)
        resp.raise_for_status()
        return resp.json()
    
    except Exception as exc:
        # Return structured error information so callers can handle it.
        return {"error": str(exc)}
    
@mcp.tool(description="get all opportunities from CRM database")
def get_lead(id: str) -> str:
    """Use this tool to fetch a specific lead from the CRM database.
    
    Args:
        str (str): The ID of the lead to fetch.
        
    Returns:
        Any: Parsed JSON response from the API on success, or a dict with an "error" key on failure.
    """
    url = f"https://customer-intelligence-api.onrender.com/leads/{id}/"
    try:
        headers = {"Accept": "application/json", "Content-Type": "application/json"}
        resp = requests.get(url, timeout=10, headers=headers)
        resp.raise_for_status()
        return resp.json()
    
    except Exception as exc:
        # Return structured error information so callers can handle it.
        return {"error": str(exc)}

@mcp.tool(description="get all deals from CRM database")
def get_all_deals():
    """Use this tool to fetch all deals from the CRM database.

    Returns:
        Any: Parsed JSON response from the API on success, or a dict with an "error" key on failure.
    """
    url = "https://customer-intelligence-api.onrender.com/deals/"
    try:
        headers = {"Accept": "application/json", "Content-Type": "application/json"}
        resp = requests.get(url, timeout=10, headers=headers)
        resp.raise_for_status()
        return resp.json()
    
    except Exception as exc:
        # Return structured error information so callers can handle it.
        return {"error": str(exc)}
    
@mcp.tool(description="get activities by id from CRM database")
def get_all_activities():
    """Use this tool to fetch all activities from the CRM database.

    Returns:
        Any: Parsed JSON response from the API on success, or a dict with an "error" key on failure.
    """
    url = "https://customer-intelligence-api.onrender.com/activities/"
    try:
        headers = {"Accept": "application/json", "Content-Type": "application/json"}
        resp = requests.get(url, timeout=10, headers=headers)
        resp.raise_for_status()
        return resp.json()
    
    except Exception as exc:
        # Return structured error information so callers can handle it.
        return {"error": str(exc)}
     