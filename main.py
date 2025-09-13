from tools.student_tools import get_student_info
from tools.college_tools import register_college_tools
from tools.course_tools import register_course_tools
from tools.branch_tools import register_branch_tools
from tools.subject_tools import register_subject_tools
from tools.fee_structure_tools import register_fee_structure_tools
from tools.exam_tools import register_exam_tools
from config import mcp

# Register all management tools
register_college_tools(mcp)
register_course_tools(mcp)
register_branch_tools(mcp)
register_subject_tools(mcp)
register_fee_structure_tools(mcp)
register_exam_tools(mcp)

if __name__ == "__main__":
    # Run as streamable HTTP server since we have host and port configured
    import asyncio
    asyncio.run(mcp.run_streamable_http_async())