import os
import json


schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "create and write or overwrite a file at a specified path relative to the working directory with a specified content to be written into the file.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "relative path to the file to be read",
                },
                "content": {
                    "type": "string",
                    "description": "content that is to be written into the file at the path specified by 'file_path'",
                }
            },
            "required": ["file_path", "content"],
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:

    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_file_abs: str = os.path.normpath(os.path.join(working_dir_abs, file_path) )
        valid_target_dir = os.path.commonpath([working_dir_abs, target_file_abs]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file_abs):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(file_path, exist_ok=True)

        with open(target_file_abs, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


    except Exception as e:
        return f"Error: writing files: {e}"
