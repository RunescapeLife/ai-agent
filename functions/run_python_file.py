import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    abs_working_dir = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(working_directory, file_path))

    if not target_file.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not target_file.endswith(".py"):
        return f'Error: File "{file_path}" is not a Python file.'
    if not os.path.exists(target_file):
        return f'Error: File "{file_path}" not found.'
    
    proc_args = ['python', file_path]
    proc_timeout = 30.0 # Maybe we can configure timeout later
    
    try:
        if args:
            proc_args.extend(args)
        result = subprocess.run(args=proc_args,stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=abs_working_dir, timeout=proc_timeout)
        if result.returncode != 0:
            return f'STDOUT: {result.stdout} | STDERR: {result.stderr} | Process exited with code {result.returncode}'
        if not result.stdout and not result.stderr:
            return "No output produced"
        return f'STDOUT: {result.stdout} | STDERR: {result.stderr}'
    except subprocess.TimeoutExpired:
        return 'Error: Process expired due to timeout argument'
    except Exception as e:
        return f'Error: executing Python file: {e}'
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes the given python file as a subprocess with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative file path where a file should be located as it pertains to the working directory. If the file is not in the working directory function will return early. If file does not end in .py it will return eraly.",
            ),
        },
    ),
)
# The 