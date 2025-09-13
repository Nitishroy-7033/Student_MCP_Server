"""
College Management Tools for MCP Server
Provides comprehensive college management functionality through API integration
"""

import httpx
from typing import List, Dict, Any, Optional
from config import APIConfig, handle_api_response, handle_request_error


# Base URL for the College Management System API
BASE_URL = APIConfig.COLLEGE_API_URL


def register_college_tools(mcp):
    """Register all college management tools with the MCP server"""
    
    @mcp.tool()
    def get_all_colleges() -> Dict[str, Any]:
        """
        Retrieve all colleges from the College Management System.
        
        Returns:
            Dict containing success status and list of all colleges or error message
        """
        try:
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(BASE_URL)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("College Management System", e)

    @mcp.tool()
    def get_college_by_id(college_id: str) -> Dict[str, Any]:
        """
        Get a specific college by its ID.
        
        Args:
            college_id: The unique identifier of the college
            
        Returns:
            Dict containing success status and college data or error message
        """
        try:
            url = f"{BASE_URL}/{college_id}"
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("College Management System", e)

    @mcp.tool()
    def create_college(
        name: str,
        address: str,
        established_year: int,
        contact_number: str,
        email: str
    ) -> Dict[str, Any]:
        """
        Create a new college in the system.
        
        Args:
            name: Name of the college
            address: Physical address of the college
            established_year: Year the college was established
            contact_number: Contact phone number
            email: Email address of the college
            
        Returns:
            Dict containing success status and created college data or error message
        """
        try:
            college_data = {
                "name": name,
                "address": address,
                "establishedYear": established_year,
                "contactNumber": contact_number,
                "email": email
            }
            
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.post(
                    BASE_URL,
                    json=college_data,
                    headers=APIConfig.DEFAULT_HEADERS
                )
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("College Management System", e)

    @mcp.tool()
    def update_college(
        college_id: str,
        name: Optional[str] = None,
        address: Optional[str] = None,
        established_year: Optional[int] = None,
        contact_number: Optional[str] = None,
        email: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Update an existing college's information.
        
        Args:
            college_id: The unique identifier of the college to update
            name: New name of the college (optional)
            address: New address of the college (optional)
            established_year: New established year (optional)
            contact_number: New contact number (optional)
            email: New email address (optional)
            
        Returns:
            Dict containing success status and updated college data or error message
        """
        try:
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                # First, get the current college data
                current_response = client.get(f"{BASE_URL}/{college_id}")
                if current_response.status_code != 200:
                    return handle_api_response(current_response)
                
                current_data = current_response.json()
                
                # Update only the provided fields
                update_data = {
                    "name": name if name is not None else current_data.get("name"),
                    "address": address if address is not None else current_data.get("address"),
                    "establishedYear": established_year if established_year is not None else current_data.get("establishedYear"),
                    "contactNumber": contact_number if contact_number is not None else current_data.get("contactNumber"),
                    "email": email if email is not None else current_data.get("email")
                }
                
                url = f"{BASE_URL}/{college_id}"
                response = client.put(
                    url,
                    json=update_data,
                    headers=APIConfig.DEFAULT_HEADERS
                )
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("College Management System", e)

    @mcp.tool()
    def delete_college(college_id: str) -> Dict[str, Any]:
        """
        Delete a college from the system.
        
        Args:
            college_id: The unique identifier of the college to delete
            
        Returns:
            Dict containing success status and confirmation message or error message
        """
        try:
            url = f"{BASE_URL}/{college_id}"
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.delete(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("College Management System", e)

    @mcp.tool()
    def search_colleges(name: str) -> Dict[str, Any]:
        """
        Search for colleges by name.
        
        Args:
            name: Name or partial name to search for
            
        Returns:
            Dict containing success status and list of matching colleges or error message
        """
        try:
            url = f"{BASE_URL}/search"
            params = {"name": name}
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(url, params=params)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return handle_request_error("College Management System", e)

    @mcp.tool()
    def get_college_summary() -> Dict[str, Any]:
        """
        Get a summary of all colleges including total count and basic statistics.
        
        Returns:
            Dict containing college statistics and summary information
        """
        try:
            with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
                response = client.get(BASE_URL)
                result = handle_api_response(response)
                
                if result["success"]:
                    colleges = result["data"]
                    summary = {
                        "total_colleges": len(colleges),
                        "established_years": [college.get("establishedYear") for college in colleges if college.get("establishedYear")],
                        "college_names": [college.get("name") for college in colleges if college.get("name")]
                    }
                    
                    if summary["established_years"]:
                        summary["oldest_college_year"] = min(summary["established_years"])
                        summary["newest_college_year"] = max(summary["established_years"])
                        summary["average_establishment_year"] = sum(summary["established_years"]) / len(summary["established_years"])
                    
                    return {"success": True, "summary": summary}
                else:
                    return result
        except httpx.RequestError as e:
            return handle_request_error("College Management System", e)