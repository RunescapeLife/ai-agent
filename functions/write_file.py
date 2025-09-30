import os
from google.genai import types

def write_file(working_directory, file_path, content):
    abs_working_dir = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(working_directory, file_path))

    if not target_file.startswith(abs_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    # Trys to create directories regardless.
    try:
        os.makedirs(os.path.dirname(target_file), exist_ok=True)
    except Exception as e:
        return f"Error: creating directory: {e}"

    try:
        with open(target_file, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except IsADirectoryError:
        return f'Error: "{file_path}" is a directory not a file'
    except Exception as e:
        return f"Error: writing to file: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file with the content provided by the content argument. If directories or files in path don't exist function will create them, otherwise it will overwrite them",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative file path where a file should be located as it pertains to the working directory. If the file is not in the working directory function will return early.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The contents that should be writted to a file.",
            ),
        },
    ),
)
# The 