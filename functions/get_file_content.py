import os, sys
from functions.check_for_permitted_working_dir import CheckPemittedWorkingDir
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config


def get_file_content(working_directory, file_path):

    try:

        directoryClass = CheckPemittedWorkingDir(working_directory, file_path)
       
        if directoryClass.valid_target_dir == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(directoryClass.target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(directoryClass.target_dir, "r") as f:
            content = f.read(config.MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {config.MAX_CHARS} characters]'

        return content
    
    except Exception as X:
        return "Error: " + X
        