import os
from google.genai import types


def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(working_directory, file_path))
    if not target_file.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    MAX_CHARS = 10000
    try:
        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if len(file_content_string) == 10000:
                return file_content_string + f'[...File "{file_path}" truncated at 10000 characters]'
            return file_content_string
    except IsADirectoryError:
        return f'Error: "{file_path}" is a directory, not a file.'
    except Exception as e:
        return f"Error: reading file: {e}"
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the file's content as a string, if content exceeds 10000 characters the function will truncate the string.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative file path where a file should be located as it pertains to the working directory. If the file is not in the working directory function will return early.",
            ),
        },
    ),
)
# The assignment operates under the assumption 1 char = 1 byte. Which is fine for the project, but in real use with unicode this would not be appropriate.