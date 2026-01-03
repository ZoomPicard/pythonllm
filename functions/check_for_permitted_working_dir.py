import os
from functions.DirectoryInfoClass import DirectoryInfoClass

def CheckPemittedWorkingDir(working_directory, directory):
    #Get Abspath for working directory
    absPath = os.path.abspath(working_directory)

    #Get Target Directory
    target_dir = os.path.normpath(os.path.join(absPath, directory))
    
    #is it valid directory
    valid_target_dir = os.path.commonpath([absPath, target_dir]) == absPath

    return DirectoryInfoClass(absPath, target_dir, valid_target_dir)