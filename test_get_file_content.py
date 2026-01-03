import unittest
from functions.get_file_content import get_file_content
import config

class TestFileContent(unittest.TestCase):
     def test_FileContentOfLargeFile(self):
        print("Checking if filename is over max character length of " + str(config.MAX_CHARS))
        filename = "lorem.txt"
        content = get_file_content("calculator", filename)
        #length
        length = len(content.encode())        
        self.assertTrue(length > config.MAX_CHARS)
        #truncation message
        text = f'[...File "{filename}" truncated at {config.MAX_CHARS} characters]'        
        self.assertTrue(text in content)
        print("All good file is correct length and contains correct content")

     def test_FileContents(self):
        filesToTry = ["main.py", "pkg/calculator.py", "/bin/cat", "phs/does_not_exist.py"]
    
        for file in filesToTry:        
            print("Checking the following file contents " + file)
            outputString = get_file_content("calculator", file)
            print(outputString + "\n")


if __name__ == "__main__":
    unittest.main()