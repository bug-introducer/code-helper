import subprocess
from typing import Any, Dict
from .base import Tool

def read_file(file_path: str) -> str:
    """Read and return the contents of a file."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {e}"

def write_file(file_path: str, content: str) -> str:
    """Write content to a file."""
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        return "File written successfully"
    except Exception as e:
        return f"Error writing file: {e}"

def run_bash(command: str) -> str:
    """Execute a shell command."""
    try:
        cp = subprocess.run(command, shell=True, capture_output=True, text=True)
        return cp.stdout + cp.stderr
    except Exception as e:
        return f"Error executing command: {e}"

class ReadTool(Tool):
    @property
    def name(self) -> str: return "Read"
    @property
    def description(self) -> str: return "Read and return the contents of a file"
    @property
    def parameters(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "The path to the file to read"}
            },
            "required": ["file_path"],
        }
    def execute(self, file_path: str) -> str:
        return read_file(file_path)

class WriteTool(Tool):
    @property
    def name(self) -> str: return "Write"
    @property
    def description(self) -> str: return "Write content to a file"
    @property
    def parameters(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "The path of the file to write to"},
                "content": {"type": "string", "description": "The content to write to the file"}
            },
            "required": ["file_path", "content"],
        }
    def execute(self, file_path: str, content: str) -> str:
        return write_file(file_path, content)

class BashTool(Tool):
    @property
    def name(self) -> str: return "Bash"
    @property
    def description(self) -> str: return "Execute a shell command"
    @property
    def parameters(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "command": {"type": "string", "description": "The command to execute"}
            },
            "required": ["command"],
        }
    def execute(self, command: str) -> str:
        return run_bash(command)
