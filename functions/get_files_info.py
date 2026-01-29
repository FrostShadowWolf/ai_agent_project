import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        elif not os.path.isdir(target_dir):
            f'Error: "{directory}" is not a directory'
        
        dir_list = os.listdir(target_dir)
        lines = []

        for name in dir_list:
            item_path = os.path.join(target_dir, name)
            is_dir = os.path.isdir(item_path)
            dir_size = os.path.getsize(item_path)
            dir_line = f"- {name}: file_size={dir_size} bytes, is_dir={is_dir}"
            lines.append(dir_line)
        
        return "\n".join(lines)

    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
