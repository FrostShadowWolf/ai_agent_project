from functions.config import MAX_CHARS
import os
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        abs_working = os.path.abspath(working_directory)
        abs_file = os.path.abspath(os.path.join(working_directory, file_path))

        if os.path.commonpath([abs_working, abs_file]) != abs_working:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(abs_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            extra_chars = f.read(1)
            if extra_chars:
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string
            # After reading the first MAX_CHARS...
            
    except Exception as e:
        return f"Error: {e}"
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the content of a specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to content you want to read",
            ),
        },
    ),
)
        
