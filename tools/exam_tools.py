"""
Exam Management Tools for MCP Server
Provides comprehensive exam management functionality through API integration
"""

import httpx
from typing import List, Dict, Any, Optional
from config import APIConfig, handle_api_response, handle_request_error


# Base URL for the Exam Management System API
BASE_URL = APIConfig.EXAM_API_URL


def register_exam_tools(mcp):
    """Register all exam management tools with the MCP server"""
    
    @mcp.tool()
    def get_all_exams() -> Dict[str, Any]:
        """
        Retrieve all exams from the Exam Management System.
        
        Returns:
            Dict containing success status and list of all exams or error message
        """
        try:
            with httpx.Client(timeout=10.0) as client:
                response = client.get(BASE_URL)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return {"success": False, "error": f"Failed to connect to Exam Management System: {str(e)}"}

    @mcp.tool()
    def get_exam_by_id(exam_id: str) -> Dict[str, Any]:
        """
        Get a specific exam by its ID.
        
        Args:
            exam_id: The unique identifier of the exam
            
        Returns:
            Dict containing success status and exam data or error message
        """
        try:
            url = f"{BASE_URL}/{exam_id}"
            with httpx.Client(timeout=10.0) as client:
                response = client.get(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return {"success": False, "error": f"Failed to connect to Exam Management System: {str(e)}"}

    @mcp.tool()
    def create_exam(
        name: str,
        description: str,
        exam_type: str,
        subject_id: str,
        branch_id: str,
        year: int,
        semester: int,
        exam_date: str,
        start_time: str,
        end_time: str,
        total_marks: int,
        duration_minutes: int,
        venue: Optional[str] = None,
        instructions: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Create a new exam in the system.
        
        Args:
            name: Name of the exam
            description: Description of the exam
            exam_type: Type of exam (Mid-Semester, End-Semester, Internal Assessment, Practical)
            subject_id: ID of the subject this exam is for
            branch_id: ID of the branch this exam applies to
            year: Year of study this exam is for
            semester: Semester this exam applies to
            exam_date: Date of the exam (format: YYYY-MM-DD)
            start_time: Start time of the exam (format: HH:MM)
            end_time: End time of the exam (format: HH:MM)
            total_marks: Total marks for this exam
            duration_minutes: Duration of the exam in minutes
            venue: Exam venue (optional)
            instructions: Special instructions for the exam (optional)
            
        Returns:
            Dict containing success status and created exam data or error message
        """
        try:
            exam_data = {
                "name": name,
                "description": description,
                "examType": exam_type,
                "subjectId": subject_id,
                "branchId": branch_id,
                "year": year,
                "semester": semester,
                "examDate": exam_date,
                "startTime": start_time,
                "endTime": end_time,
                "totalMarks": total_marks,
                "durationMinutes": duration_minutes
            }
            
            if venue:
                exam_data["venue"] = venue
            if instructions:
                exam_data["instructions"] = instructions
            
            with httpx.Client(timeout=10.0) as client:
                response = client.post(
                    BASE_URL,
                    json=exam_data,
                    headers={"Content-Type": "application/json"}
                )
                return handle_api_response(response)
        except httpx.RequestError as e:
            return {"success": False, "error": f"Failed to connect to Exam Management System: {str(e)}"}

    @mcp.tool()
    def update_exam(
        exam_id: str,
        name: Optional[str] = None,
        description: Optional[str] = None,
        exam_type: Optional[str] = None,
        subject_id: Optional[str] = None,
        branch_id: Optional[str] = None,
        year: Optional[int] = None,
        semester: Optional[int] = None,
        exam_date: Optional[str] = None,
        start_time: Optional[str] = None,
        end_time: Optional[str] = None,
        total_marks: Optional[int] = None,
        duration_minutes: Optional[int] = None,
        venue: Optional[str] = None,
        instructions: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Update an existing exam's information.
        
        Args:
            exam_id: The unique identifier of the exam to update
            name: New name (optional)
            description: New description (optional)
            exam_type: New exam type (optional)
            subject_id: New subject ID (optional)
            branch_id: New branch ID (optional)
            year: New year (optional)
            semester: New semester (optional)
            exam_date: New exam date (optional)
            start_time: New start time (optional)
            end_time: New end time (optional)
            total_marks: New total marks (optional)
            duration_minutes: New duration (optional)
            venue: New venue (optional)
            instructions: New instructions (optional)
            
        Returns:
            Dict containing success status and updated exam data or error message
        """
        try:
            with httpx.Client(timeout=10.0) as client:
                # First, get the current exam data
                current_response = client.get(f"{BASE_URL}/{exam_id}")
                if current_response.status_code != 200:
                    return handle_api_response(current_response)
                
                current_data = current_response.json()
                
                # Update only the provided fields
                update_data = {
                    "name": name if name is not None else current_data.get("name"),
                    "description": description if description is not None else current_data.get("description"),
                    "examType": exam_type if exam_type is not None else current_data.get("examType"),
                    "subjectId": subject_id if subject_id is not None else current_data.get("subjectId"),
                    "branchId": branch_id if branch_id is not None else current_data.get("branchId"),
                    "year": year if year is not None else current_data.get("year"),
                    "semester": semester if semester is not None else current_data.get("semester"),
                    "examDate": exam_date if exam_date is not None else current_data.get("examDate"),
                    "startTime": start_time if start_time is not None else current_data.get("startTime"),
                    "endTime": end_time if end_time is not None else current_data.get("endTime"),
                    "totalMarks": total_marks if total_marks is not None else current_data.get("totalMarks"),
                    "durationMinutes": duration_minutes if duration_minutes is not None else current_data.get("durationMinutes"),
                    "venue": venue if venue is not None else current_data.get("venue"),
                    "instructions": instructions if instructions is not None else current_data.get("instructions")
                }
                
                url = f"{BASE_URL}/{exam_id}"
                response = client.put(
                    url,
                    json=update_data,
                    headers={"Content-Type": "application/json"}
                )
                return handle_api_response(response)
        except httpx.RequestError as e:
            return {"success": False, "error": f"Failed to connect to Exam Management System: {str(e)}"}

    @mcp.tool()
    def delete_exam(exam_id: str) -> Dict[str, Any]:
        """
        Delete an exam from the system.
        
        Args:
            exam_id: The unique identifier of the exam to delete
            
        Returns:
            Dict containing success status and confirmation message or error message
        """
        try:
            url = f"{BASE_URL}/{exam_id}"
            with httpx.Client(timeout=10.0) as client:
                response = client.delete(url)
                return handle_api_response(response)
        except httpx.RequestError as e:
            return {"success": False, "error": f"Failed to connect to Exam Management System: {str(e)}"}

    @mcp.tool()
    def get_exam_summary() -> Dict[str, Any]:
        """
        Get a summary of all exams including count by type and statistics.
        
        Returns:
            Dict containing exam statistics and summary information
        """
        try:
            with httpx.Client(timeout=10.0) as client:
                response = client.get(BASE_URL)
                result = handle_api_response(response)
                
                if result["success"]:
                    exams = result["data"]
                    summary = {
                        "total_exams": len(exams),
                        "exams_by_type": {},
                        "exams_by_year": {},
                        "exams_by_semester": {},
                        "exams_by_subject": {},
                        "exams_by_branch": {},
                        "total_marks": 0,
                        "upcoming_exams": [],
                        "past_exams": []
                    }
                    
                    from datetime import datetime, date
                    today = date.today()
                    
                    for exam in exams:
                        # Count by exam type
                        exam_type = exam.get("examType", "Unknown")
                        summary["exams_by_type"][exam_type] = summary["exams_by_type"].get(exam_type, 0) + 1
                        
                        # Count by year
                        year = exam.get("year")
                        if year:
                            summary["exams_by_year"][year] = summary["exams_by_year"].get(year, 0) + 1
                        
                        # Count by semester
                        semester = exam.get("semester")
                        if semester:
                            summary["exams_by_semester"][semester] = summary["exams_by_semester"].get(semester, 0) + 1
                        
                        # Count by subject
                        subject_id = exam.get("subjectId")
                        if subject_id:
                            summary["exams_by_subject"][subject_id] = summary["exams_by_subject"].get(subject_id, 0) + 1
                        
                        # Count by branch
                        branch_id = exam.get("branchId")
                        if branch_id:
                            summary["exams_by_branch"][branch_id] = summary["exams_by_branch"].get(branch_id, 0) + 1
                        
                        # Sum total marks
                        total_marks = exam.get("totalMarks", 0)
                        summary["total_marks"] += total_marks
                        
                        # Categorize by date
                        exam_date_str = exam.get("examDate")
                        if exam_date_str:
                            try:
                                exam_date = datetime.strptime(exam_date_str, "%Y-%m-%d").date()
                                if exam_date >= today:
                                    summary["upcoming_exams"].append({
                                        "id": exam.get("id"),
                                        "name": exam.get("name"),
                                        "date": exam_date_str,
                                        "type": exam.get("examType")
                                    })
                                else:
                                    summary["past_exams"].append({
                                        "id": exam.get("id"),
                                        "name": exam.get("name"),
                                        "date": exam_date_str,
                                        "type": exam.get("examType")
                                    })
                            except ValueError:
                                pass  # Invalid date format
                    
                    if exams:
                        summary["average_marks_per_exam"] = summary["total_marks"] / len(exams)
                    
                    # Sort upcoming and past exams by date
                    summary["upcoming_exams"].sort(key=lambda x: x["date"])
                    summary["past_exams"].sort(key=lambda x: x["date"], reverse=True)
                    
                    summary["upcoming_exams_count"] = len(summary["upcoming_exams"])
                    summary["past_exams_count"] = len(summary["past_exams"])
                    
                    return {"success": True, "summary": summary}
                else:
                    return result
        except httpx.RequestError as e:
            return {"success": False, "error": f"Failed to connect to Exam Management System: {str(e)}"}