# Agentic Terminal MCP Server

A Python-based MCP (Model Context Protocol) server that enables AI assistants to interact with terminal operations through standardized MCP tools. It provides a secure HTTP-based connection, making it easy to integrate terminal capabilities with MCP-compatible clients.

## Features

- **MCP Integration:** Exposes terminal functionality through the Model Context Protocol.
- **HTTP Transport:** Runs as an HTTP MCP server.
- **Authentication:** Uses bearer-token authentication to secure server access.
- **PyPI Package:** Install and run directly using `uvx`.
- **Easy Integration:** Connects with MCP-compatible AI clients and gateways.

## Tools Available

The server provides the following 9 tools:

| Tool | Description |
|---|---|
| `bash(command)` | Execute terminal commands. |
| `python_code(code)` | Execute Python code directly. |
| `python_file(file)` | Execute a Python file. |
| `glob(pattern)` | Find files matching a specified pattern. |
| `grep(pattern, file)` | Search for specific text inside a file. |
| `read_file(file)` | Read the contents of a file. |
| `write_file(file, content)` | Create or update a file with the given content. |
| `create_folder(folder)` | Create a new folder. |
| `delete_folder(folder)` | Delete a folder and its contents. |

## Installation

Run the package directly using:

```bash
uvx --from prachi-agentic-terminal mcp-pypi
```

## Configuration

Set your authentication token before starting the server.

**PowerShell:**

```powershell
$env:MCP_AUTH_TOKEN = "your-secret-token"
```

For other environments, configure `MCP_AUTH_TOKEN` as an environment variable.

## Server Endpoint

Once started, the MCP server runs at:

```text
http://127.0.0.1:8000/mcp
```

## Tech Stack

- Python
- FastMCP
- Model Context Protocol (MCP)
- HTTP Transport
- uv / PyPI

## Use Cases

- Connecting AI assistants with terminal-related functionality.
- Executing Python code through MCP clients.
- Searching, reading, and modifying files.
- Managing folders and executing terminal commands.
- Integrating terminal tools into MCP-based workflows.

## Author

**Prachi Dubey**
