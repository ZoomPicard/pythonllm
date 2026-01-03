import os
from functions.check_for_permitted_working_dir import CheckPemittedWorkingDir

def write_file(working_directory, file_path, content):
    try:
        directoryClass = CheckPemittedWorkingDir(working_directory, file_path)
        
        if directoryClass.valid_target_dir == False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(directoryClass.target_dir) == True:
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        #Create any sub folders in path
        os.makedirs(directoryClass.absPath, exist_ok=True)

        with open(directoryClass.target_dir, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as X:
        return "Error: " + X