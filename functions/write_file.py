import os

def write_file(working_directory, file_path, content):
    try:
        abs_working = os.path.abspath(working_directory)
        abs_file = os.path.abspath(os.path.join(working_directory, file_path))
        
        if os.path.commonpath([abs_working, abs_file]) != abs_working:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(abs_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        dir_path = os.path.dirname(abs_file)
        os.makedirs(dir_path, exist_ok=True)
        
        with open(abs_file, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"