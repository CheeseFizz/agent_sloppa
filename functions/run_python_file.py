import os, subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    try:
        resolved_wd = os.path.abspath(working_directory)
        resolved_path = os.path.abspath(os.path.join(resolved_wd, file_path))

        if not os.path.exists(resolved_path):
            return f'Error: File "{file_path}" not found.'
        
        if not resolved_path.startswith(resolved_wd):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(resolved_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        if not resolved_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        
        cmd_args = ["python", resolved_path] + args
        
        output = subprocess.run(
            cmd_args,
            cwd=resolved_wd,
            capture_output=True,
            timeout=30,
        )

        outstr = ""

        if output.returncode != 0:
            outstr += f"Process exited with code {output.returncode}\n"
        if not output.stderr and not output.stdout:
            outstr += f"No output produced.\n"
        outstr += f"STDOUT: {output.stdout}\n"
        outstr += f"STDERR: {output.stderr}\n"

        return outstr
        
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes the python file at the provided file path with the provided arguments; constrained to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the python file to execute, relative to the working directory.",
            ),
            # "args": types.Schema(
            #     type=types.Type.ARRAY,
            #     description="The list of arguments to pass to the python file.",
            #     items=
            # ),
        },
    ),
)