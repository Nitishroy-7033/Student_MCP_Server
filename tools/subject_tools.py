"""
Subject Management Tools for MCP Server
Provides comprehensive subject management functionality through API integration
"""

import httpx
from typing import List, Dict, Any, Optional
from mcp.server.fastmcp import FastMCP
from config import APIConfig, handle_api_response, handle_request_error


# Base URL for the Subject Management System API
BASE_URL = APIConfig.SUBJECT_API_URL


def register_subject_tools(mcp: FastMCP):
    """Register all subject management tools with the MCP server"""
    
    @mcp.tool()
    def get_all_subjects() -> Dict[str, Any]:
        """
        Retrieve all subjects from the Subject Management System.
        
        Returns:
            Dict containing success status and list of all subjects or error message
        """
        try:
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(BASE_URL)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Subject Management System", e)

    @mcp.tool()
    def get_subject_by_id(subject_id: str) -> Dict[str, Any]:
        """
        Get a specific subject by its ID.
        
        Args:
            subject_id: The unique identifier of the subject
            
        Returns:
            Dict containing success status and subject data or error message
        """
        try:
            url = f"{BASE_URL}/{subject_id}"
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Subject Management System", e)

    @mcp.tool()
    def create_subject(
        name: str,
        description: str,
        branch_id: str,
        year: int,
        semester: int,
        credits: int,
        code: Optional[str] = None,
        subject_type: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Create a new subject in the system.
        
        Args:
            name: Name of the subject
            description: Description of the subject
            branch_id: ID of the branch this subject belongs to
            year: Year of study (1, 2, 3, 4, etc.)
            semester: Semester (1 or 2)
            credits: Number of credits for this subject
            code: Subject code (optional)
            subject_type: Type of subject (Theory, Practical, Lab, etc.) (optional)
            
        Returns:
            Dict containing success status and created subject data or error message
        """
        try:
            subject_data = {
                "name": name,
                "description": description,
                "branchId": branch_id,
                "year": year,
                "semester": semester,
                "credits": credits
            }
            
            if code:
                subject_data["code"] = code
            if subject_type:
                subject_data["subjectType"] = subject_type
            
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.post(
                    BASE_URL,
                    json=subject_data,
                    headers=APIConfig.DEFAULT_HEADERS
                )
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Subject Management System", e)

    @mcp.tool()
    def delete_subject(subject_id: str) -> Dict[str, Any]:
        """
        Delete a subject from the system.
        
        Args:
            subject_id: The unique identifier of the subject to delete
            
        Returns:
            Dict containing success status and confirmation message or error message
        """
        try:
            url = f"{BASE_URL}/{subject_id}"
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.delete(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Subject Management System", e)

    @mcp.tool()
    def get_subjects_by_branch_id(branch_id: str) -> Dict[str, Any]:
        """
        Get all subjects for a specific branch.
        
        Args:
            branch_id: The unique identifier of the branch
            
        Returns:
            Dict containing success status and list of subjects for the branch or error message
        """
        try:
            url = f"{BASE_URL}/branch/{branch_id}"
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Subject Management System", e)

    @mcp.tool()
    def get_subjects_by_branch_year_semester(
        branch_id: str,
        year: int,
        semester: int
    ) -> Dict[str, Any]:
        """
        Get subjects for specific branch, year and semester.
        
        Args:
            branch_id: The unique identifier of the branch
            year: Year of study (1, 2, 3, 4, etc.)
            semester: Semester (1 or 2)
            
        Returns:
            Dict containing success status and list of subjects matching criteria or error message
        """
        try:
            url = f"{BASE_URL}/branch/{branch_id}/year/{year}/semester/{semester}"
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("Subject Management System", e)

    @mcp.tool()
    def get_subject_summary() -> Dict[str, Any]:
        """
        Get a summary of all subjects including total count and statistics.
        
        Returns:
            Dict containing subject statistics and summary information
        """
        try:
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(BASE_URL)
                result = handle_api_response(response)
                
                if result["success"]:
                    subjects = result["data"]
                    summary = {
                        "total_subjects": len(subjects),
                        "subjects_by_year": {},
                        "subjects_by_semester": {},
                        "subjects_by_branch": {},
                        "total_credits": 0,
                        "subjects_by_type": {}
                    }
                    
                    for subject in subjects:
                        # Count by year
                        year = subject.get("year")
                        if year:
                            summary["subjects_by_year"][year] = summary["subjects_by_year"].get(year, 0) + 1
                        
                        # Count by semester
                        semester = subject.get("semester")
                        if semester:
                            summary["subjects_by_semester"][semester] = summary["subjects_by_semester"].get(semester, 0) + 1
                        
                        # Count by branch
                        branch_id = subject.get("branchId")
                        if branch_id:
                            summary["subjects_by_branch"][branch_id] = summary["subjects_by_branch"].get(branch_id, 0) + 1
                        
                        # Sum credits
                        credits = subject.get("credits", 0)
                        summary["total_credits"] += credits
                        
                        # Count by type
                        subject_type = subject.get("subjectType", "Unknown")
                        summary["subjects_by_type"][subject_type] = summary["subjects_by_type"].get(subject_type, 0) + 1
                    
                    if subjects:
                        summary["average_credits_per_subject"] = summary["total_credits"] / len(subjects)
                    
                    return {"success": True, "summary": summary}
                else:
                    return result
        except httpx.RequestError as e:
            return handle_request_error("Subject Management System", e)