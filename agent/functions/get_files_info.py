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
    except Exception as e:
        print(e)
