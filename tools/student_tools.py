from mcp.server.fastmcp import FastMCP


mcp = FastMCP(
    name="cms-mcp-server",
    host="localhost",
    port=25565,
)

@mcp.tool()
def get_student_info(student_id: int) -> dict:
    """
    Get student information by student ID.
    """
    # Dummy data for demonstration purposes
    students = {
        1: {"name": "Alice", "age": 20, "major": "Computer Science"},
        2: {"name": "Bob", "age": 22, "major": "Mathematics"},
        3: {"name": "Charlie", "age": 21, "major": "Physics"},
    }
    return students.get(student_id, {"error": "Student not found"})