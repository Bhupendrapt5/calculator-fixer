from os import path
from google.genai import types
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_working_dir = path.abspath(working_directory)
        target_path = path.normpath(path.join(abs_working_dir, file_path))
        
        validate_target_path = path.commonpath([target_path, abs_working_dir]) == abs_working_dir

        if not validate_target_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        # Check if the file exists
        if not path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        # Check if the file is a Python file
        if not target_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        # Run the Python file
        command = ["python", target_path]
        if args is not None:
            command.extend(args)

        completed_process = subprocess.run(command,
                        cwd=abs_working_dir,
                       check=True, 
                       capture_output=True,
                       text=True, 
                       timeout=30)

        if completed_process.returncode != 0:
            return f'Process exited with code {completed_process.returncode}'
        
        if completed_process.stderr:
            return f'STDERR: {completed_process.stderr}'
        
        if completed_process.stdout:
            return f'STDOUT: {completed_process.stdout}'
        
        return "No output produced"

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute an existing Python (.py) file located under the working directory. Use this whenever the user asks to run or execute a Python script.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Arguments to pass to the Python file",
            ),
        },
    ),
)