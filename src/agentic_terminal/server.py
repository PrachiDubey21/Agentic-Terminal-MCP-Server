from fastmcp import FastMCP
from . import tools
import os
from fastmcp.server.auth import StaticTokenVerifier

auth_token = os.environ.get("MCP_AUTH_TOKEN")

if not auth_token:
    raise RuntimeError("MCP_AUTH_TOKEN environment variable is missing")

auth = StaticTokenVerifier(
    tokens={
        auth_token: {
            "sub": "prachi",
            "client_id": "agentic-terminal-client"
        }
    }
)

mcp = FastMCP(
    "Agentic Terminal",
    auth=auth
)

@mcp.tool()
def bash(command: str) -> str:
    """Execute a terminal command in the project workspace."""
    return tools.bash(command)


@mcp.tool()
def python_code(code: str) -> str:
    """Execute Python code and return its output."""
    return tools.python_code(code)


@mcp.tool()
def python_file(file: str) -> str:
    """Execute a Python file from the project workspace."""
    return tools.python_file(file)


@mcp.tool()
def glob(pattern: str) -> list[str]:
    """Find files using a pattern such as src/**/*.py."""
    return tools.glob(pattern)


@mcp.tool()
def grep(pattern: str, file: str) -> str:
    """Search for a pattern inside a workspace file."""
    return tools.grep(pattern, file)


@mcp.tool()
def read_file(file: str) -> str:
    """Read a file from the project workspace."""
    return tools.read_file(file)


@mcp.tool()
def write_file(file: str, content: str) -> str:
    """Write content to a file inside the workspace."""
    return tools.write_file(file, content)


@mcp.tool()
def create_folder(folder: str) -> str:
    """Create a folder inside the project workspace."""
    return tools.create_folder(folder)


@mcp.tool()
def delete_folder(folder: str) -> str:
    """Delete a folder and its contents from the workspace."""
    return tools.delete_folder(folder)


def main():
    """Run the Agentic Terminal MCP server using HTTP."""
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8000,
    )


if __name__ == "__main__":
    main()
