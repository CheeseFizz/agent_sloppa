import os
from .config import *

def get_file_content(working_directory, file_path):
    try:
        resolved_wd = os.path.abspath(working_directory)
        resolved_path = os.path.abspath(os.path.join(resolved_wd, file_path))

        if not os.path.exists(resolved_path):
            return f'Error: Cannot read "{file_path}" as it does not exist'
        
        if not resolved_path.startswith(resolved_wd):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(resolved_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        

        with open(resolved_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
        
        if len(file_content_string) == MAX_CHARS:
            file_content_string += f'[...File "{file_path}" truncated at 10000 characters]'

        return file_content_string
    
    except Exception as e:
        return f"Error: {e}"