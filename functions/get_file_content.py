import os
import json

from config import CHAR_LIMIT

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": f"Retrieves the content (at most {MAX_CHARS} characters) of a specified file within the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_file_abs: str = os.path.normpath(os.path.join(working_dir_abs, file_path) )
        valid_target_dir = os.path.commonpath([working_dir_abs, target_file_abs]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_abs):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        content: str = ""

        with open(target_file_abs, "r") as f:
            content = f.read(CHAR_LIMIT)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {CHAR_LIMIT} characters]'
        return content




    except Exception as e:
        return f"Error: getting files: {e}"
