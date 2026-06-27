from os import path
from google.genai import types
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
   

schema_get_files_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads a file from a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read from, relative to the working directory",
            ),
        },
    ),
)