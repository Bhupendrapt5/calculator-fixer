from os import path, makedirs
from google.genai import types


def write_file_content(working_directory: str, file_path: str, content: str) -> str:
    try:
        # Get the absolute path
        abs_working_dir = path.abspath(working_directory)
        target_path = path.normpath(path.join(abs_working_dir, file_path))
        # Check if the file is inside the working directory
        validate_target_path = path.commonpath([target_path, abs_working_dir]) == abs_working_dir

        # Check if the file is inside the working directory
        if not validate_target_path:
            return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'
        
        # Check if the file exists
        if  path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        # Check if the parent directory exists
        parent_fire = path.dirname(target_path)
        if not path.isdir(parent_fire):
            makedirs(parent_fire)
            
        with open("target_path", "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'


schema_write_files_content = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file from a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path","content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="contet to write to the file",
            ),
        },
    ),
)