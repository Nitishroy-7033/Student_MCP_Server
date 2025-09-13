"""
Fee Structure Management Tools for MCP Server
Provides comprehensive fee structure management functionality through API integration
"""

import httpx
from typing import List, Dict, Any, Optional
from mcp.server.fastmcp import FastMCP


# Base URL for the Fee Structure Management System API
BASE_URL = "http://localhost:5298/api/FeeStructure"


def handle_api_response(response: httpx.Response) -> Dict[str, Any]:
    """
    Handle API response and return appropriate result
    """
    try:
        if response.status_code == 200:
            return {"success": True, "data": response.json()}
        elif response.status_code == 201:
            return {"success": True, "data": response.json(), "message": "Created successfully"}
        elif response.status_code == 204:
            return {"success": True, "message": "Deleted successfully"}
        elif response.status_code == 404:
            return {"success": False, "error": "Fee structure not found"}
        elif response.status_code == 400:
            return {"success": False, "error": "Bad request - Invalid data provided"}
        else:
            return {"success": False, "error": f"API returned status code: {response.status_code}"}
    except httpx.RequestError as e:
        return {"success": False, "error": f"Network error: {str(e)}"}
    except Exception as e:
        return {"success": False, "error": f"Unexpected error: {str(e)}"}


def register_fee_structure_tools(mcp: FastMCP):
    """Register all fee structure management tools with the MCP server"""
    
    @mcp.tool()
    def get_all_fee_structures() -> Dict[str, Any]:
        """
        Retrieve all fee structures from the Fee Structure Management System.
        
        Returns:
            Dict containing success status and list of all fee structures or error message
        """
        try:
            with httpx.Client(timeout=10.0) as client:
                response = client.get(BASE_URL)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return {"success": False, "error": f"Failed to connect to Fee Structure Management System: {str(e)}"}

    @mcp.tool()
    def get_fee_structure_by_id(fee_structure_id: str) -> Dict[str, Any]:
        """
        Get a specific fee structure by its ID.
        
        Args:
            fee_structure_id: The unique identifier of the fee structure
            
        Returns:
            Dict containing success status and fee structure data or error message
        """
        try:
            url = f"{BASE_URL}/{fee_structure_id}"
            with httpx.Client(timeout=10.0) as client:
                response = client.get(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return {"success": False, "error": f"Failed to connect to Fee Structure Management System: {str(e)}"}

    @mcp.tool()
    def create_fee_structure(
        name: str,
        description: str,
        amount: float,
        course_id: str,
        branch_id: str,
        year: int,
        semester: int,
        fee_type: str,
        due_date: Optional[str] = None,
        is_mandatory: bool = True
    ) -> Dict[str, Any]:
        """
        Create a new fee structure in the system.
        
        Args:
            name: Name of the fee structure
            description: Description of the fee structure
            amount: Fee amount
            course_id: ID of the course this fee structure applies to
            branch_id: ID of the branch this fee structure applies to
            year: Year of study this fee applies to
            semester: Semester this fee applies to
            fee_type: Type of fee (Tuition, Lab, Library, Sports, etc.)
            due_date: Due date for the fee payment (optional, format: YYYY-MM-DD)
            is_mandatory: Whether this fee is mandatory (default: True)
            
        Returns:
            Dict containing success status and created fee structure data or error message
        """
        try:
            fee_structure_data = {
                "name": name,
                "description": description,
                "amount": amount,
                "courseId": course_id,
                "branchId": branch_id,
                "year": year,
                "semester": semester,
                "feeType": fee_type,
                "isMandatory": is_mandatory
            }
            
            if due_date:
                fee_structure_data["dueDate"] = due_date
            
            with httpx.Client(timeout=10.0) as client:
                response = client.post(
                    BASE_URL,
                    json=fee_structure_data,
                    headers={"Content-Type": "application/json"}
                )
                return handle_api_response(response)
        except httpx.RequestError as e:
            return {"success": False, "error": f"Failed to connect to Fee Structure Management System: {str(e)}"}

    @mcp.tool()
    def update_fee_structure(
        fee_structure_id: str,
        name: Optional[str] = None,
        description: Optional[str] = None,
        amount: Optional[float] = None,
        course_id: Optional[str] = None,
        branch_id: Optional[str] = None,
        year: Optional[int] = None,
        semester: Optional[int] = None,
        fee_type: Optional[str] = None,
        due_date: Optional[str] = None,
        is_mandatory: Optional[bool] = None
    ) -> Dict[str, Any]:
        """
        Update an existing fee structure's information.
        
        Args:
            fee_structure_id: The unique identifier of the fee structure to update
            name: New name (optional)
            description: New description (optional)
            amount: New amount (optional)
            course_id: New course ID (optional)
            branch_id: New branch ID (optional)
            year: New year (optional)
            semester: New semester (optional)
            fee_type: New fee type (optional)
            due_date: New due date (optional)
            is_mandatory: New mandatory status (optional)
            
        Returns:
            Dict containing success status and updated fee structure data or error message
        """
        try:
            with httpx.Client(timeout=10.0) as client:
                # First, get the current fee structure data
                current_response = client.get(f"{BASE_URL}/{fee_structure_id}")
                if current_response.status_code != 200:
                    return handle_api_response(current_response)
                
                current_data = current_response.json()
                
                # Update only the provided fields
                update_data = {
                    "name": name if name is not None else current_data.get("name"),
                    "description": description if description is not None else current_data.get("description"),
                    "amount": amount if amount is not None else current_data.get("amount"),
                    "courseId": course_id if course_id is not None else current_data.get("courseId"),
                    "branchId": branch_id if branch_id is not None else current_data.get("branchId"),
                    "year": year if year is not None else current_data.get("year"),
                    "semester": semester if semester is not None else current_data.get("semester"),
                    "feeType": fee_type if fee_type is not None else current_data.get("feeType"),
                    "dueDate": due_date if due_date is not None else current_data.get("dueDate"),
                    "isMandatory": is_mandatory if is_mandatory is not None else current_data.get("isMandatory")
                }
                
                url = f"{BASE_URL}/{fee_structure_id}"
                response = client.put(
                    url,
                    json=update_data,
                    headers={"Content-Type": "application/json"}
                )
                return handle_api_response(response)
        except httpx.RequestError as e:
            return {"success": False, "error": f"Failed to connect to Fee Structure Management System: {str(e)}"}

    @mcp.tool()
    def delete_fee_structure(fee_structure_id: str) -> Dict[str, Any]:
        """
        Delete a fee structure from the system.
        
        Args:
            fee_structure_id: The unique identifier of the fee structure to delete
            
        Returns:
            Dict containing success status and confirmation message or error message
        """
        try:
            url = f"{BASE_URL}/{fee_structure_id}"
            with httpx.Client(timeout=10.0) as client:
                response = client.delete(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return {"success": False, "error": f"Failed to connect to Fee Structure Management System: {str(e)}"}

    @mcp.tool()
    def get_fee_structure_summary() -> Dict[str, Any]:
        """
        Get a summary of all fee structures including total amount and statistics.
        
        Returns:
            Dict containing fee structure statistics and summary information
        """
        try:
            with httpx.Client(timeout=10.0) as client:
                response = client.get(BASE_URL)
                result = handle_api_response(response)
                
                if result["success"]:
                    fee_structures = result["data"]
                    summary = {
                        "total_fee_structures": len(fee_structures),
                        "total_amount": 0,
                        "fees_by_type": {},
                        "fees_by_year": {},
                        "fees_by_semester": {},
                        "fees_by_course": {},
                        "fees_by_branch": {},
                        "mandatory_fees_count": 0,
                        "optional_fees_count": 0
                    }
                    
                    for fee in fee_structures:
                        # Sum total amount
                        amount = fee.get("amount", 0)
                        summary["total_amount"] += amount
                        
                        # Count by fee type
                        fee_type = fee.get("feeType", "Unknown")
                        summary["fees_by_type"][fee_type] = summary["fees_by_type"].get(fee_type, 0) + 1
                        
                        # Count by year
                        year = fee.get("year")
                        if year:
                            summary["fees_by_year"][year] = summary["fees_by_year"].get(year, 0) + 1
                        
                        # Count by semester
                        semester = fee.get("semester")
                        if semester:
                            summary["fees_by_semester"][semester] = summary["fees_by_semester"].get(semester, 0) + 1
                        
                        # Count by course
                        course_id = fee.get("courseId")
                        if course_id:
                            summary["fees_by_course"][course_id] = summary["fees_by_course"].get(course_id, 0) + 1
                        
                        # Count by branch
                        branch_id = fee.get("branchId")
                        if branch_id:
                            summary["fees_by_branch"][branch_id] = summary["fees_by_branch"].get(branch_id, 0) + 1
                        
                        # Count mandatory vs optional
                        if fee.get("isMandatory", True):
                            summary["mandatory_fees_count"] += 1
                        else:
                            summary["optional_fees_count"] += 1
                    
                    if fee_structures:
                        summary["average_fee_amount"] = summary["total_amount"] / len(fee_structures)
                    
                    return {"success": True, "summary": summary}
                else:
                    return result
        except httpx.RequestError as e:
            return {"success": False, "error": f"Failed to connect to Fee Structure Management System: {str(e)}"}