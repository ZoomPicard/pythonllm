import unittest
from functions.write_file import write_file

class TestFileWrite(unittest.TestCase):
     def test_FileWriting(self):
        output = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
        print(output)
        output = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
        print(output)
        output = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        print(output)

if __name__ == "__main__":
    unittest.main()