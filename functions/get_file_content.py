from os import path

from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
   try:
        # Get the absolute path
        abs_working_dir = path.abspath(working_directory)
        target_path = path.normpath(path.join(abs_working_dir, file_path))
        # Check if the file is inside the working directory
        validate_target_path = path.commonpath([target_path, abs_working_dir]) == abs_working_dir

        # Check if the file is inside the working directory
        if not validate_target_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        # Check if the file exists
        if not path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        content = ""
        # Read the first MAX_CHARS
        with open(target_path, "r") as f:
            content = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content
   
   except Exception as e:
        return f'Error: {e}'