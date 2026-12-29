import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        working_directory_abs = os.path.abspath(working_directory)
        raw_path = os.path.join(working_directory_abs, file_path)
        sanitized_path = os.path.normpath(raw_path)
        valid_path= os.path.commonpath([sanitized_path, working_directory_abs]) == working_directory_abs
        
        if not valid_path:
            print(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(sanitized_path):
            print(f'Error: "{file_path}" does not exist or is not a regular file')
        if ".py" not in sanitized_path:
            print(f'Error: "{file_path}" is not a Python file')
        if valid_path:
            command = ["python", sanitized_path]
            if args:
                command.extend(args)
            
            result = subprocess.run(command, text=True, timeout=30, capture_output=True)
            
            if result.returncode != 0:
                print(f"Process exited with code {result.returncode}")
            if result.stdout == "" and result.stderr == "":
                print("No output produced")
            elif result.stdout:
                print(f"STDOUT: {result.stdout}")
            if result.stderr:
                print(f"STDERR: {result.stderr}")
        return result.stdout
    
    except Exception as e:
        print(f"Error: executing Python file: {e}")    

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a python file with optionally provided command line arguments and returns the stdout string",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to a file, relative to the working directory (default is the working directory itself)",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "Optional string arguments that will be provided as command line arguments to the file",
                },
            },
            "required": ["file_path"],
        },
    },
}                