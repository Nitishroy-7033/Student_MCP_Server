"""
Course Management Tools for MCP Server
Provides comprehensive course management functionality through API integration
"""

import httpx
from typing import List, Dict, Any, Optional
from mcp.server.fastmcp import FastMCP
from config import APIConfig, handle_api_response, handle_request_error


# Base URL for the Course Management System API
BASE_URL = APIConfig.COURSE_API_URL


def register_course_tools(mcp: FastMCP):
    """Register all course management tools with the MCP server"""
    
    @mcp.tool()
    def get_all_courses() -> Dict[str, Any]:
        """
        Retrieve all courses from the Course Management System.
        
        Returns:
            Dict containing success status and list of all courses or error message
        """
        try:
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(BASE_URL)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Course Management System", e)

    @mcp.tool()
    def get_course_by_id(course_id: str) -> Dict[str, Any]:
        """
        Get a specific course by its ID.
        
        Args:
            course_id: The unique identifier of the course
            
        Returns:
            Dict containing success status and course data or error message
        """
        try:
            url = f"{BASE_URL}/{course_id}"
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Course Management System", e)

    @mcp.tool()
    def create_course(
        name: str,
        description: str,
        duration_years: int,
        college_id: str,
        code: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Create a new course in the system.
        
        Args:
            name: Name of the course
            description: Description of the course
            duration_years: Duration of the course in years
            college_id: ID of the college offering this course
            code: Course code (optional)
            
        Returns:
            Dict containing success status and created course data or error message
        """
        try:
            course_data = {
                "name": name,
                "description": description,
                "durationYears": duration_years,
                "collegeId": college_id
            }
            
            if code:
                course_data["code"] = code
            
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.post(
                    BASE_URL,
                    json=course_data,
                    headers=APIConfig.DEFAULT_HEADERS
                )
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Course Management System", e)

    @mcp.tool()
    def delete_course(course_id: str) -> Dict[str, Any]:
        """
        Delete a course from the system.
        
        Args:
            course_id: The unique identifier of the course to delete
            
        Returns:
            Dict containing success status and confirmation message or error message
        """
        try:
            url = f"{BASE_URL}/{course_id}"
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.delete(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Course Management System", e)

    @mcp.tool()
    def get_courses_by_college_id(college_id: str) -> Dict[str, Any]:
        """
        Get all courses for a specific college.
        
        Args:
            college_id: The unique identifier of the college
            
        Returns:
            Dict containing success status and list of courses for the college or error message
        """
        try:
            url = f"{BASE_URL}/college/{college_id}"
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Course Management System", e)

    @mcp.tool()
    def get_course_summary() -> Dict[str, Any]:
        """
        Get a summary of all courses including total count and statistics.
        
        Returns:
            Dict containing course statistics and summary information
        """
        try:
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(BASE_URL)
                result = handle_api_response(response)
                
                if result["success"]:
                    courses = result["data"]
                    summary = {
                        "total_courses": len(courses),
                        "course_names": [course.get("name") for course in courses if course.get("name")],
                        "duration_years": [course.get("durationYears") for course in courses if course.get("durationYears")],
                        "colleges_with_courses": list(set([course.get("collegeId") for course in courses if course.get("collegeId")]))
                    }
                    
                    if summary["duration_years"]:
                        summary["average_duration"] = sum(summary["duration_years"]) / len(summary["duration_years"])
                        summary["min_duration"] = min(summary["duration_years"])
                        summary["max_duration"] = max(summary["duration_years"])
                    
                    summary["total_colleges_offering_courses"] = len(summary["colleges_with_courses"])
                    
                    return {"success": True, "summary": summary}
                else:
                    return result
        except httpx.RequestError as e:
            return handle_request_error("Course Management System", e)