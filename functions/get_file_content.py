import os
schema_get_files_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Gets the content of the file",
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
            },
            "required": ["working_directory", "file_path"]
        },
    },
}
MAX_CHARS = 10_000
def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        full_path = os.path.join(working_directory, file_path)
        absPath = os.path.abspath(full_path)
        workingAbsPath = os.path.abspath(working_directory)
        if workingAbsPath != os.path.commonpath([workingAbsPath, absPath]):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        else:
            with open(full_path, "r") as f:
                file_content_string = f.read(MAX_CHARS)
                if f.read(1):
                    file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                return file_content_string
    except Exception as e:
        return f"Error: {e}"