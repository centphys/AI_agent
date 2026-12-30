import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_directory_abs = os.path.abspath(working_directory)
        raw_path = os.path.join(working_directory_abs, directory)
        sanitized_path = os.path.normpath(raw_path)
        valid_target_dir = os.path.commonpath([sanitized_path, working_directory_abs]) == working_directory_abs
        
        if not valid_target_dir:
            print(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        if not os.path.isdir(sanitized_path):
            print(f'Error: "{directory}" is not a directory')
        if valid_target_dir:
            print(f'Success: "{directory}" is within the working directory')

        # Now we list the files and directories
            dir_list = os.listdir(sanitized_path)
            print("Result for current directory:")
            contents = list(map(lambda x: f"- {x}: file_size={os.path.getsize(os.path.join(sanitized_path, x))} bytes, is_dir={os.path.isdir(os.path.join(sanitized_path, x))}", dir_list))
            for line in contents:
                print(line)
        return "\n".join(contents)
    except Exception as e:
        print(e)

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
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