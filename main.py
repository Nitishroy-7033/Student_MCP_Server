from tools.student_tools import mcp, get_student_info

if __name__ == "__main__":
    # Run as streamable HTTP server since we have host and port configured
    import asyncio
    asyncio.run(mcp.run_streamable_http_async())