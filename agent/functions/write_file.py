import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_directory_abs = os.path.abspath(working_directory)
        raw_path = os.path.join(working_directory_abs, file_path)
        sanitized_path = os.path.normpath(raw_path)
        valid_path= os.path.commonpath([sanitized_path, working_directory_abs]) == working_directory_abs
        
        if not valid_path:
            print(f'Error: Cannot write to "{sanitized_path}" as it is outside the permitted working directory')
        if os.path.isdir(sanitized_path):
            print(f'Error: Cannot write to "{sanitized_path}" as it is a directory')
        if valid_path:
            # Make sure parent dir exists
            os.makedirs(os.path.dirname(sanitized_path), exist_ok=True)

            with open(sanitized_path, "w") as f:
                f.write(content)
                print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        print(e)    

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes provided content string to a specificied file relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to a file, relative to the working directory (default is the working directory itself)",
                },
                "content": {
                    "type": "string",
                    "description": "Text string that will be written to the specified file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}        