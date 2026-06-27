from os import path, listdir
from google.genai import types

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:

        abs_working_dir = path.abspath(working_directory)
        target_dir = path.normpath(path.join(abs_working_dir, directory))
        validate_target_path = path.commonpath([target_dir, abs_working_dir]) == abs_working_dir

        if not validate_target_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        dir_info = ""
        
        for i in listdir(target_dir):
            item_path = path.join(target_dir, i)
            is_dir = path.isdir(item_path)
            size = path.getsize(item_path)
            dir_info += f'- {i} file_size={size} bytes, is_dir={is_dir}\n'
        
        return dir_info
    except Exception as e:
        return f'Error: {e}'


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        required=["directory"],
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)