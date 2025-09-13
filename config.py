"""
Configuration file for College Management System MCP Server
Contains centralized MCP configuration and API settings
"""

import os
from mcp.server.fastmcp import FastMCP

# Render provides PORT in environment variables
PORT = int(os.environ.get("PORT", 8000))

mcp = FastMCP(
    name="cms-mcp-server",
    host="0.0.0.0",   # Bind to all network interfaces
    port=PORT,        # Use Render's assigned port
)

# API Configuration
class APIConfig:
    """API configuration for College Management System"""
    
    # Base API URL
    BASE_API_URL = "https://cms-backend-server.onrender.com/api"
    
    # Individual module endpoints
    COLLEGE_API_URL = f"{BASE_API_URL}/College"
    COURSE_API_URL = f"{BASE_API_URL}/Course"
    BRANCH_API_URL = f"{BASE_API_URL}/Branch"
    STUDENT_API_URL = f"{BASE_API_URL}/Student"
    SUBJECT_API_URL = f"{BASE_API_URL}/Subject"
    FEE_STRUCTURE_API_URL = f"{BASE_API_URL}/FeeStructure"
    EXAM_API_URL = f"{BASE_API_URL}/Exam"
    
    # Request configuration
    DEFAULT_TIMEOUT = 10.0
    DEFAULT_HEADERS = {"Content-Type": "application/json"}


# HTTP Response Handler - Centralized error handling
import httpx
from typing import Dict, Any

def handle_api_response(response: httpx.Response) -> Dict[str, Any]:
    """
    Centralized API response handler for consistent error handling across all modules
    
    Args:
        response: httpx.Response object
        
    Returns:
        Dict containing success status and data or error message
    """
    try:
        if response.status_code == 200:
            return {"success": True, "data": response.json()}
        elif response.status_code == 201:
            return {"success": True, "data": response.json(), "message": "Created successfully"}
        elif response.status_code == 204:
            return {"success": True, "message": "Deleted successfully"}
        elif response.status_code == 404:
            return {"success": False, "error": "Resource not found"}
        elif response.status_code == 400:
            return {"success": False, "error": "Bad request - Invalid data provided"}
        elif response.status_code == 401:
            return {"success": False, "error": "Unauthorized access"}
        elif response.status_code == 403:
            return {"success": False, "error": "Forbidden - Access denied"}
        elif response.status_code == 500:
            return {"success": False, "error": "Internal server error"}
        else:
            return {"success": False, "error": f"API returned status code: {response.status_code}"}
    except httpx.RequestError as e:
        return {"success": False, "error": f"Network error: {str(e)}"}
    except ValueError as e:
        return {"success": False, "error": f"Invalid JSON response: {str(e)}"}
    except Exception as e:
        return {"success": False, "error": f"Unexpected error: {str(e)}"}


def handle_request_error(module_name: str, error: Exception) -> Dict[str, Any]:
    """
    Centralized request error handler
    
    Args:
        module_name: Name of the module where error occurred
        error: Exception that occurred
        
    Returns:
        Dict containing error information
    """
    return {"success": False, "error": f"Failed to connect to {module_name}: {str(error)}"}