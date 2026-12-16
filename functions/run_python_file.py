import os
import subprocess
schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "List of arguments",
                },
            },
            "required": ["file_path"]
        },
    },
}
def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    
    try:
        full_path = os.path.join(working_directory, file_path)
        absPath = os.path.abspath(full_path)
        workingAbsPath = os.path.abspath(working_directory)
        if workingAbsPath != os.path.commonpath([workingAbsPath, absPath]):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(full_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        elif not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        else:
            command = ["python", absPath]
            if args:
                command.extend(args)
            result = subprocess.run(command, capture_output=True, text=True)
            result_output = []
            if result.stdout:
                result_output.append(f"STDOUT: {result.stdout}")
            if result.stderr:
                result_output.append(f"STDERR: {result.stderr}")
            if not result.stderr and not result.stdout:
                result_output.append("No output produced")
            if result.returncode != 0:
                result_output.append(f"Process exited with code {result.returncode}")
            return "\n".join(result_output)

    except Exception as e:
        return f"Error: executing Python file: {e}"