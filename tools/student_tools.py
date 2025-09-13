"""
Student Management Tools for MCP Server
Provides comprehensive student management functionality through API integration
"""

import httpx
from typing import List, Dict, Any, Optional
from config import mcp, APIConfig, handle_api_response, handle_request_error


# Base URL for the Student Management System API
BASE_URL = APIConfig.STUDENT_API_URL


@mcp.tool()
def get_student_info(student_id: int) -> dict:
    """
    Get student information by student ID (legacy method for backward compatibility).
    """
    # Dummy data for demonstration purposes
    students = {
        1: {"name": "Alice", "age": 20, "major": "Computer Science"},
        2: {"name": "Bob", "age": 22, "major": "Mathematics"},
        3: {"name": "Charlie", "age": 21, "major": "Physics"},
    }
    return students.get(student_id, {"error": "Student not found"})


@mcp.tool()
def get_all_students() -> Dict[str, Any]:
    """
    Retrieve all students from the Student Management System.
    
    Returns:
        Dict containing success status and list of all students or error message
    """
    try:
        with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
            response = client.get(BASE_URL)
            return handle_api_response(response)
    except httpx.RequestError as e:
        return handle_request_error("Student Management System", e)


@mcp.tool()
def get_student_by_id(student_id: str) -> Dict[str, Any]:
    """
    Get a specific student by their ID.
    
    Args:
        student_id: The unique identifier of the student
        
    Returns:
        Dict containing success status and student data or error message
    """
    try:
        url = f"{BASE_URL}/{student_id}"
        with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
            response = client.get(url)
            return handle_api_response(response)
    except httpx.RequestError as e:
        return handle_request_error("Student Management System", e)


@mcp.tool()
def create_student(
    name: str,
    email: str,
    phone: str,
    address: str,
    student_id: str,
    college_id: str,
    course_id: str,
    branch_id: str,
    year: int
) -> Dict[str, Any]:
    """
    Create a new student in the system.
    
    Args:
        name: Full name of the student
        email: Email address of the student
        phone: Phone number of the student
        address: Physical address of the student
        student_id: Student ID (e.g., MABT2024001)
        college_id: ID of the college
        course_id: ID of the course
        branch_id: ID of the branch
        year: Current year of study
        
    Returns:
        Dict containing success status and created student data or error message
    """
    try:
        student_data = {
            "name": name,
            "email": email,
            "phone": phone,
            "address": address,
            "studentId": student_id,
            "collegeId": college_id,
            "courseId": course_id,
            "branchId": branch_id,
            "year": year
        }
        
        with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
            response = client.post(
                BASE_URL,
                json=student_data,
                headers=APIConfig.DEFAULT_HEADERS
            )
            return handle_api_response(response)
    except httpx.RequestError as e:
        return handle_request_error("Student Management System", e)


@mcp.tool()
def update_student(
    student_id: str,
    name: Optional[str] = None,
    email: Optional[str] = None,
    phone: Optional[str] = None,
    address: Optional[str] = None,
    college_id: Optional[str] = None,
    course_id: Optional[str] = None,
    branch_id: Optional[str] = None,
    year: Optional[int] = None
) -> Dict[str, Any]:
    """
    Update an existing student's information.
    
    Args:
        student_id: The unique identifier of the student to update
        name: New name (optional)
        email: New email (optional)
        phone: New phone number (optional)
        address: New address (optional)
        college_id: New college ID (optional)
        course_id: New course ID (optional)
        branch_id: New branch ID (optional)
        year: New year of study (optional)
        
    Returns:
        Dict containing success status and updated student data or error message
    """
    try:
        with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
            # First, get the current student data
            current_response = client.get(f"{BASE_URL}/{student_id}")
            if current_response.status_code != 200:
                return handle_api_response(current_response)
            
            current_data = current_response.json()
            
            # Update only the provided fields
            update_data = {
                "name": name if name is not None else current_data.get("name"),
                "email": email if email is not None else current_data.get("email"),
                "phone": phone if phone is not None else current_data.get("phone"),
                "address": address if address is not None else current_data.get("address"),
                "studentId": current_data.get("studentId"),  # Student ID should not be changed
                "collegeId": college_id if college_id is not None else current_data.get("collegeId"),
                "courseId": course_id if course_id is not None else current_data.get("courseId"),
                "branchId": branch_id if branch_id is not None else current_data.get("branchId"),
                "year": year if year is not None else current_data.get("year")
            }
            
            url = f"{BASE_URL}/{student_id}"
            response = client.put(
                url,
                json=update_data,
                headers=APIConfig.DEFAULT_HEADERS
            )
            return handle_api_response(response)
    except httpx.RequestError as e:
        return handle_request_error("Student Management System", e)


@mcp.tool()
def delete_student(student_id: str) -> Dict[str, Any]:
    """
    Delete a student from the system.
    
    Args:
        student_id: The unique identifier of the student to delete
        
    Returns:
        Dict containing success status and confirmation message or error message
    """
    try:
        url = f"{BASE_URL}/{student_id}"
        with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
            response = client.delete(url)
            return handle_api_response(response)
    except httpx.RequestError as e:
        return handle_request_error("Student Management System", e)


@mcp.tool()
def get_student_summary() -> Dict[str, Any]:
    """
    Get a summary of all students including total count and statistics.
    
    Returns:
        Dict containing student statistics and summary information
    """
    try:
        with httpx.Client(timeout=APIConfig.DEFAULT_TIMEOUT) as client:
            response = client.get(BASE_URL)
            result = handle_api_response(response)
            
            if result["success"]:
                students = result["data"]
                summary = {
                    "total_students": len(students),
                    "students_by_year": {},
                    "students_by_college": {},
                    "students_by_course": {},
                    "students_by_branch": {}
                }
                
                for student in students:
                    # Count by year
                    year = student.get("year")
                    if year:
                        summary["students_by_year"][year] = summary["students_by_year"].get(year, 0) + 1
                    
                    # Count by college
                    college_id = student.get("collegeId")
                    if college_id:
                        summary["students_by_college"][college_id] = summary["students_by_college"].get(college_id, 0) + 1
                    
                    # Count by course
                    course_id = student.get("courseId")
                    if course_id:
                        summary["students_by_course"][course_id] = summary["students_by_course"].get(course_id, 0) + 1
                    
                    # Count by branch
                    branch_id = student.get("branchId")
                    if branch_id:
                        summary["students_by_branch"][branch_id] = summary["students_by_branch"].get(branch_id, 0) + 1
                
                return {"success": True, "summary": summary}
            else:
                return result
    except httpx.RequestError as e:
        return handle_request_error("Student Management System", e)