# College Management System MCP Server

A modular, Python-based MCP (Model Context Protocol) server for managing all aspects of a college management system. This server acts as a bridge to a RESTful ASP.NET Core backend, providing tools for colleges, courses, branches, students, subjects, fee structures, and exams.

## Features

- **Centralized Configuration**: All API endpoints and MCP server settings are managed in `config.py`.
- **Modular Tools**: Each management domain (college, course, branch, student, subject, fee structure, exam) is implemented as a separate tool file.
- **Comprehensive API Coverage**: Supports CRUD and search operations for all major college management entities.
- **Consistent Error Handling**: Centralized error and response handling for all HTTP requests.
- **Easy Extensibility**: Add new tools or endpoints by following the existing pattern.

## Project Structure

```
Student_MCP_Server/
├── config.py                # Centralized configuration (MCP, API URLs, error handling)
├── main.py                  # MCP server entry point
├── tools/
│   ├── student_tools.py     # Student management tools
│   ├── college_tools.py     # College management tools
│   ├── course_tools.py      # Course management tools
│   ├── branch_tools.py      # Branch management tools
│   ├── subject_tools.py     # Subject management tools
│   ├── fee_structure_tools.py # Fee structure management tools
│   └── exam_tools.py        # Exam management tools
├── pyproject.toml           # Project dependencies
├── uv.lock                  # Lock file for dependencies
└── README.md                # This file
```

## Quick Start

1. **Install dependencies** (using [uv](https://github.com/astral-sh/uv) or pip):
   ```sh
   uv pip install -r requirements.txt
   # or
   pip install -r requirements.txt
   ```

2. **Configure your backend API**
   - Ensure your ASP.NET Core backend is running at the URL specified in `config.py` (default: `http://localhost:5298/api`).
   - Adjust `config.py` if your API base URL or port is different.

3. **Run the MCP server**
   ```sh
   uv run main.py
   # or
   python main.py
   ```

4. **Use the tools**
   - The MCP server exposes tools for all major college management operations.
   - Integrate with your AI agent, automation, or use as a backend for other services.

## Tool Examples

Each tool is registered with the MCP server and can be called programmatically. Example usage:

```python
from config import mcp
from tools.college_tools import register_college_tools

register_college_tools(mcp)

# Now you can call:
result = mcp.tools['get_all_colleges']()
print(result)
```

## Configuration

All configuration is centralized in `config.py`:
- **MCP server settings** (host, port, name)
- **API endpoints** for each management domain
- **Default HTTP timeout and headers**
- **Centralized error handling**

## Extending the Server

To add a new management domain or endpoint:
1. Create a new tool file in `tools/` (e.g., `library_tools.py`).
2. Import `APIConfig`, `handle_api_response`, and `handle_request_error` from `config.py`.
3. Register your tool in `main.py`.

## License

This project is for educational and demonstration purposes.
