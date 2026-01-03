import os
from google import genai
from google.genai import types
from functions.check_for_permitted_working_dir import CheckPemittedWorkingDir

def get_files_info(working_directory, directory="."):

    try:       

        directoryClass = CheckPemittedWorkingDir(working_directory, directory)
        
        if os.path.isdir(directoryClass.target_dir) == False:
            return f'Error: "{directory}" is not a directory'

        if directoryClass.valid_target_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        outputString = ""

        for file in os.listdir(directoryClass.target_dir):            
            #if not os.path.isdir(os.path.join(target_dir, file)):
            fileName = os.fsdecode(file)
            fileSize = os.path.getsize(os.path.join(directoryClass.target_dir, file))
            isDir = os.path.isdir(os.path.join(directoryClass.target_dir, file))
            outputString += ("- " + fileName + ": file_size=" + str(fileSize) + " bytes, is_dir=" + str(isDir) + "\n")
            
        outputString = outputString[:-1]
        return outputString

    except Exception as X:
        return "Error: " + X



