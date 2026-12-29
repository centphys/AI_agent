import os
from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
        try:
            working_directory_abs = os.path.abspath(working_directory)
            raw_path = os.path.join(working_directory_abs, file_path)
            sanitized_path = os.path.normpath(raw_path)
            valid_path= os.path.commonpath([sanitized_path, working_directory_abs]) == working_directory_abs
            
            if not valid_path:
                print(f'Error: Cannot read "{sanitized_path}" as it is outside the permitted working directory')
            if not os.path.isfile(sanitized_path):
                print(f'Error: File not found or is not a regular file: "{sanitized_path}"')
            file_content_string = ""
            if valid_path:
                with open(sanitized_path, "r") as f:
                    file_content_string = f.read(MAX_CHARS)
                    if f.read(1):
                        file_content_string += f'[..File "{valid_path}" truncated at {MAX_CHARS} characters]'

            return file_content_string

        except Exception as e:
             print(e)

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Returns the contents of a specificied file relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to a file, relative to the working directory (default is the working directory itself)",
                },
            },
            "required": ["file_path"],
        },
    },
}