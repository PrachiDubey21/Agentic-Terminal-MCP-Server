import glob as glob_module
import re
import shutil
import subprocess
import sys
from pathlib import Path


# Workspace: MCP_PYPI project root
WORKSPACE = Path(__file__).resolve().parents[2].resolve()

# Safety limits
TIMEOUT = 30
MAX_OUTPUT = 20_000


def _get_path(path: str) -> Path:
    """Resolve a path and restrict access to the workspace."""

    target = (WORKSPACE / path).resolve()

    try:
        target.relative_to(WORKSPACE)
    except ValueError:
        raise ValueError("Access outside the workspace is not allowed.")

    return target


def _limit_output(output: str) -> str:
    """Limit returned output size."""

    if len(output) > MAX_OUTPUT:
        return output[:MAX_OUTPUT] + "\n... Output truncated."

    return output


def bash(command: str) -> str:
    """Execute a terminal command in the workspace."""

    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=WORKSPACE,
            capture_output=True,
            text=True,
            timeout=TIMEOUT,
            errors="replace",
        )

        output = result.stdout

        if result.stderr:
            output += "\n" + result.stderr

        if result.returncode != 0:
            output += f"\nCommand exited with code {result.returncode}"

        return _limit_output(output.strip())

    except subprocess.TimeoutExpired:
        return f"Command timed out after {TIMEOUT} seconds."

    except Exception as e:
        return f"Command execution error: {e}"


def python_code(code: str) -> str:
    """Execute Python code and return its output."""

    try:
        result = subprocess.run(
            [sys.executable, "-c", code],
            cwd=WORKSPACE,
            capture_output=True,
            text=True,
            timeout=TIMEOUT,
            errors="replace",
        )

        output = result.stdout

        if result.stderr:
            output += "\n" + result.stderr

        if result.returncode != 0:
            output += f"\nPython exited with code {result.returncode}"

        return _limit_output(output.strip())

    except subprocess.TimeoutExpired:
        return f"Python code timed out after {TIMEOUT} seconds."

    except Exception as e:
        return f"Python execution error: {e}"


def python_file(file: str) -> str:
    """Execute a Python file inside the workspace."""

    try:
        file_path = _get_path(file)

        if not file_path.is_file():
            return f"File not found: {file}"

        if file_path.suffix.lower() != ".py":
            return "Only Python (.py) files can be executed."

        result = subprocess.run(
            [sys.executable, str(file_path)],
            cwd=WORKSPACE,
            capture_output=True,
            text=True,
            timeout=TIMEOUT,
            errors="replace",
        )

        output = result.stdout

        if result.stderr:
            output += "\n" + result.stderr

        if result.returncode != 0:
            output += f"\nPython file exited with code {result.returncode}"

        return _limit_output(output.strip())

    except subprocess.TimeoutExpired:
        return f"Python file timed out after {TIMEOUT} seconds."

    except Exception as e:
        return f"Python file execution error: {e}"


def glob(pattern: str) -> list[str]:
    """Find files using a pattern, for example src/**/*.py."""

    try:
        if Path(pattern).is_absolute() or ".." in Path(pattern).parts:
            return ["Invalid pattern: use a relative workspace pattern."]

        matches = glob_module.glob(
            str(WORKSPACE / pattern),
            recursive=True,
        )

        results = []

        for match in matches:
            path = Path(match).resolve()

            try:
                path.relative_to(WORKSPACE)
                results.append(
                    path.relative_to(WORKSPACE).as_posix()
                )
            except ValueError:
                continue

        return results[:500]

    except Exception as e:
        return [f"File search error: {e}"]


def grep(pattern: str, file: str) -> str:
    """Search for a regular expression in a file."""

    try:
        file_path = _get_path(file)

        if not file_path.is_file():
            return f"File not found: {file}"

        content = file_path.read_text(
            encoding="utf-8",
            errors="replace",
        )

        matches = []

        for line_number, line in enumerate(
            content.splitlines(),
            start=1,
        ):
            if re.search(pattern, line, re.IGNORECASE):
                matches.append(f"{line_number}: {line}")

        if not matches:
            return "No matching lines found."

        return _limit_output("\n".join(matches))

    except re.error as e:
        return f"Invalid search pattern: {e}"

    except Exception as e:
        return f"Search error: {e}"


def read_file(file: str) -> str:
    """Read a file from the workspace."""

    try:
        file_path = _get_path(file)

        if not file_path.is_file():
            return f"File not found: {file}"

        content = file_path.read_text(
            encoding="utf-8",
            errors="replace",
        )

        return _limit_output(content)

    except Exception as e:
        return f"File reading error: {e}"


def write_file(file: str, content: str) -> str:
    """Write content to a file in the workspace."""

    try:
        file_path = _get_path(file)

        file_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        file_path.write_text(
            content,
            encoding="utf-8",
        )

        return f"Content written to '{file}' successfully."

    except Exception as e:
        return f"File writing error: {e}"


def create_folder(folder: str) -> str:
    """Create a folder inside the workspace."""

    try:
        folder_path = _get_path(folder)

        folder_path.mkdir(
            parents=True,
            exist_ok=False,
        )

        return f"Folder '{folder}' created successfully."

    except FileExistsError:
        return f"Folder '{folder}' already exists."

    except Exception as e:
        return f"Folder creation error: {e}"


def delete_folder(folder: str) -> str:
    """Delete a folder and its contents from the workspace."""

    try:
        folder_path = _get_path(folder)

        if folder_path == WORKSPACE:
            return "Error: Cannot delete the workspace root folder."

        if not folder_path.exists():
            return f"Folder '{folder}' does not exist."

        if not folder_path.is_dir():
            return f"'{folder}' is not a folder."

        shutil.rmtree(folder_path)

        return f"Folder '{folder}' deleted successfully."

    except Exception as e:
        return f"Folder deletion error: {e}"
