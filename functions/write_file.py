import os
from google.genai import types 

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file in a specified directory relative to the working directory",
    parameters=types.Schema(
    type=types.Type.OBJECT,
    required=["file_path", "content"],
    properties={
        "file_path": types.Schema(
            type=types.Type.STRING,
            description="Path to the file to write, relative to the working directory",
            ),
        "content": types.Schema(
            type=types.Type.STRING,
            description="Content to write to the file",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    try:
        abs_work_dir = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_work_dir, file_path))

        # Check if target_file is in working_directory
        valid_target_file = os.path.commonpath([abs_work_dir, target_file]) == abs_work_dir

        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        # Create directory if it doesn't exist
        target_dir = os.path.dirname(target_file)
        if not os.path.exists(target_dir):
            os.makedirs(target_dir, exist_ok=True)

        with open(target_file, 'w') as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {str(e)}"