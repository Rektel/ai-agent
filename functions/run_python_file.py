import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file in a specified directory relative to the working directory",
    parameters=types.Schema(
    type=types.Type.OBJECT,
    required=["file_path", "args"],
    properties={
        "file_path": types.Schema(
            type=types.Type.STRING,
            description="Path to the Python file to run, relative to the working directory",
            ),
        "args": types.Schema(
            type=types.Type.ARRAY,
            description="Arguments to pass to the Python file",
            items=types.Schema(type=types.Type.STRING),
        ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_work_dir = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(abs_work_dir, file_path))

        # Check if target is in working_directory
        valid_target = os.path.commonpath([abs_work_dir, target]) == abs_work_dir
        if not valid_target:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target]
        if args is not None:
            command.extend(args)
        
        CompletedProcess = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, cwd=abs_work_dir, timeout=30)
        if CompletedProcess.returncode != 0:
            return f"Process exited with code {CompletedProcess.returncode}."
        if CompletedProcess.stdout and CompletedProcess.stderr is None:
            return f"No output produced."
        result = f"STDOUT: {CompletedProcess.stdout}\nSTDERR: {CompletedProcess.stderr}"
        return result

    except Exception as e:
        return f"Error: {str(e)}"
    