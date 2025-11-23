import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        resolved_wd = os.path.abspath(working_directory)
        resolved_path = os.path.abspath(os.path.join(resolved_wd, file_path))

        if not os.path.exists(os.path.dirname(resolved_path)):
            os.makedirs(os.path.dirname(resolved_path))
            
        
        if not resolved_path.startswith(resolved_wd):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        with open(resolved_path, "w") as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    
    except Exception as e:
        return f"Error: {e}"
    

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to the file specified; constrained to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to write, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file."
            ),
        },
    ),
)