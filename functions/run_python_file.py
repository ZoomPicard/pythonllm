import os
from functions.check_for_permitted_working_dir import CheckPemittedWorkingDir
import subprocess

def run_python_file(working_directory, file_path, args=None):

    try:
        directoryClass = CheckPemittedWorkingDir(working_directory, file_path)
            
        if directoryClass.valid_target_dir == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(directoryClass.target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not file_path[-3:] == '.py':
            return f'Error: "{file_path}" is not a Python file'
            
        command = ["python", directoryClass.target_dir]

        if not args == None:
            command.extend(args)

        completedProcess = subprocess.run(command, capture_output=True, text=True, timeout=30)

        output = ""
        if not completedProcess.returncode == 0:
            output += f"Process exited with code {completedProcess.returncode}"

        if completedProcess.stdout == None and completedProcess.stderr == None:
            output += "No output produced"
        else:
            output += "STDOUT: " + completedProcess.stdout + "\n"
            output += "STDERR: " + completedProcess.stderr

        return output
        

    except Exception as X:
        return f"Error: executing Python file: {X}"