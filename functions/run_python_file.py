import os
import json
import subprocess



schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a python (as identified by the '.py' suffix ) file in a specified directory relative to the working directory and returns the output from the STDOUT and STDERR streams, if the file outputted anything in these streams",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "relative path to the file to be read",
                },
                "args": {
                    "type": "array",
                    "description": "list of the additional or arguments to run the file with.",
                    "items": {
                        "type": "string",
                        "description": "each item is one argument"
                    },
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_file_abs: str = os.path.normpath(os.path.join(working_dir_abs, file_path) )
        valid_target_dir = os.path.commonpath([working_dir_abs, target_file_abs]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_abs):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file_abs]

        if args != None:
            for arg in args:
                command.extend(arg)

        process = subprocess.run(command, capture_output=True, timeout=30, check=True, text=True)

        output: str = ""

        if process.returncode != 0:
            output += f"Process exited with code {process.returncode}"
        if len(process.stdout) == 0 or len(process.stderr) == 0:
            output += "No output produced"
        output += f"\nSTDOUT: {process.stdout}\nSTDERR: {process.stderr}"
        return output




    except Exception as e:
        return f"Error: getting files: {e}"
