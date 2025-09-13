"""
Branch Management Tools for MCP Server
Provides comprehensive branch management functionality through API integration
"""

import httpx
from typing import List, Dict, Any, Optional
from mcp.server.fastmcp import FastMCP
from config import APIConfig, handle_api_response, handle_request_error


# Base URL for the Branch Management System API
BASE_URL = APIConfig.BRANCH_API_URL


def register_branch_tools(mcp: FastMCP):
    """Register all branch management tools with the MCP server"""
    
    @mcp.tool()
    def get_all_branches() -> Dict[str, Any]:
        """
        Retrieve all branches from the Branch Management System.
        
        Returns:
            Dict containing success status and list of all branches or error message
        """
        try:
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(BASE_URL)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Branch Management System", e)

    @mcp.tool()
    def get_branch_by_id(branch_id: str) -> Dict[str, Any]:
        """
        Get a specific branch by its ID.
        
        Args:
            branch_id: The unique identifier of the branch
            
        Returns:
            Dict containing success status and branch data or error message
        """
        try:
            url = f"{BASE_URL}/{branch_id}"
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Branch Management System", e)

    @mcp.tool()
    def create_branch(
        name: str,
        course_id: str,
        code: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Create a new branch in the system.
        
        Args:
            name: Name of the branch
            courseId: ID of the course this branch belongs to
            code: Branch code (optional)
            
        Returns:
            Dict containing success status and created branch data or error message
        """
        try:
            branch_data = {
                "name": name,
                "courseId": course_id
            }
            
            if code:
                branch_data["code"] = code
            
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.post(
                    BASE_URL,
                    json=branch_data,
                    headers=APIConfig.DEFAULT_HEADERS
                )
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Branch Management System", e)

    @mcp.tool()
    def delete_branch(branch_id: str) -> Dict[str, Any]:
        """
        Delete a branch from the system.
        
        Args:
            branch_id: The unique identifier of the branch to delete
            
        Returns:
            Dict containing success status and confirmation message or error message
        """
        try:
            url = f"{BASE_URL}/{branch_id}"
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.delete(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Branch Management System", e)

    @mcp.tool()
    def get_branches_by_course_id(course_id: str) -> Dict[str, Any]:
        """
        Get all branches for a specific course.
        
        Args:
            course_id: The unique identifier of the course
            
        Returns:
            Dict containing success status and list of branches for the course or error message
        """
        try:
            url = f"{BASE_URL}/course/{course_id}"
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Branch Management System", e)

    @mcp.tool()
    def get_branch_summary() -> Dict[str, Any]:
        """
        Get a summary of all branches including total count and statistics.
        
        Returns:
            Dict containing branch statistics and summary information
        """
        try:
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(BASE_URL)
                result = handle_api_response(response)
                
                if result["success"]:
                    branches = result["data"]
                    summary = {
                        "total_branches": len(branches),
                        "branch_names": [branch.get("name") for branch in branches if branch.get("name")],
                        "courses_with_branches": list(set([branch.get("courseId") for branch in branches if branch.get("courseId")]))
                    }
                    
                    summary["total_courses_with_branches"] = len(summary["courses_with_branches"])
                    
                    # Count branches per course
                    course_branch_count = {}
                    for branch in branches:
                        course_id = branch.get("courseId")
                        if course_id:
                            course_branch_count[course_id] = course_branch_count.get(course_id, 0) + 1
                    
                    if course_branch_count:
                        summary["branches_per_course"] = course_branch_count
                        summary["max_branches_per_course"] = max(course_branch_count.values())
                        summary["min_branches_per_course"] = min(course_branch_count.values())
                        summary["average_branches_per_course"] = sum(course_branch_count.values()) / len(course_branch_count)
                    
                    return {"success": True, "summary": summary}
                else:
                    return result
        except httpx.RequestError as e:
            return handle_request_error("Branch Management System", e)