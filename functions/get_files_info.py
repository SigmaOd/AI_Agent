import os
import json


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status. Does not read the contents itself.",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_dir_abs: str = os.path.normpath(os.path.join(working_dir_abs, directory) )
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir_abs]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir_abs):
            return f'Error: "{directory}" is not a directory'

        file_data: list[str] = []
        target_dir_files: list = os.listdir(target_dir_abs)
        if target_dir_files == []:
            return f'Error {directory} is empty'
        for item_index in range(len(target_dir_files)):
            name: str = target_dir_files[item_index]
            item_path_abs: str = os.path.normpath(os.path.join(target_dir_abs, name) )
            file_size: int = os.path.getsize(item_path_abs)
            is_dir: bool = os.path.isdir(item_path_abs)
            item_data: str = f"- {name}: file_size={file_size} bytes, is_dir={is_dir}"
            file_data.append(item_data)
        file_info: str = "\n".join(file_data)

        # print(file_info)


        return file_info




    except Exception as e:
        return f"Error: listing files: {e}"
