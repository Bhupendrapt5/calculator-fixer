from os import path

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:

        abs_working_dir = path.abspath(working_directory)
        target_dir = path.normpath(path.join(abs_working_dir, directory))
        validate_target_path = path.commonpath([target_dir, abs_working_dir]) == abs_working_dir

        if not validate_target_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not path.isdir(directory):
            return f'Error: "{directory}" is not a directory'
        
        return f'Success: "{directory}" is within the working directory'
    except Exception as e:
        return f'Error: {e}'