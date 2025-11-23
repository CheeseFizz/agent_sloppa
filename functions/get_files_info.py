import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        resolved_wd = os.path.abspath(working_directory)
        resolved_path = os.path.abspath(os.path.join(resolved_wd, directory))

        if not os.path.exists(resolved_path):
            return f'Error: Cannot list "{directory}" as it does not exist'
        
        if not resolved_path.startswith(resolved_wd):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if not os.path.isdir(resolved_path):
            return f'Error: "{directory}" is not a directory'
    
        return_list = []
        for item in os.listdir(resolved_path):
            try:
                item_path = os.path.join(resolved_path, item)
                return_list.append(f"- {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}")
            except Exception as e:
                return_list += f"Error: {e}"

        return "\n".join(return_list)
    
    except Exception as e:
        return f"Error: {e}"
    

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)