import unittest
from functions.get_files_info import get_files_info


class TestFileInfo(unittest.TestCase):
     def test_FileInfoOutput(self):

        foldersToTry = ["main.py", ".", "pkg", "/bin", "../"]
        
        for folder in foldersToTry:        
            outputString = get_files_info("calculator", folder)
            directoryName = folder
            if folder == ".":
                directoryName = "current"
            print("Result for " + directoryName + " directory:")
            print(outputString + "\n")
        

if __name__ == "__main__":
    unittest.main()