import os
schema_write_file= {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write to a file",
        "parameters": {
            "type": "object",
            "properties": {
                "working_directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
                "file_path": {
                    "type": "string",
                    "description": "Path to the file",
                },
                "content": {
                    "type": "string",
                    "description": "content you want to write to the file",
                },
            },
            "required": ["working_directory", "file_path", "content"]
        },
    },
}
def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        full_path = os.path.join(working_directory, file_path)
        absPath = os.path.abspath(full_path)
        workingAbsPath = os.path.abspath(working_directory)
        parent_dir = os.path.dirname(full_path)
        if workingAbsPath != os.path.commonpath([workingAbsPath, absPath]):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        elif os.path.isdir(full_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        else:
            os.makedirs(parent_dir, exist_ok=True)
            with open(full_path, "w") as f:
                f.write(content)
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"