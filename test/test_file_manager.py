import os
import shutil
import unittest
import src.file_manager as file_manager

class TestFileManager(unittest.TestCase):

    CHECKSUM = '0a3666a0710c08aa6d0de92ce72beeb5b93124cce1bf3701c9d6cdeb543cb73e'
    FILE_CONTENT = 'test-content'
    FILE_PATH = os.path.join(os.path.dirname(__file__), 'test.txt')
    FILE_NAME = 'test.txt'

    def setUp(self):
        current_dir = os.path.dirname(__file__)
        self.directory = os.path.join(current_dir, 'test')
        self.subdirectory = 'subdir'
        self.file_manager = file_manager.FileManager(self.directory)

        # root directory
        os.makedirs(self.directory, exist_ok=True)
        shutil.copy(self.FILE_PATH, os.path.join(self.directory, self.FILE_NAME))

        # subdirectory
        os.makedirs(os.path.join(self.directory, self.subdirectory), exist_ok=True)
        shutil.copy(self.FILE_PATH, os.path.join(self.directory, self.subdirectory, self.FILE_NAME))

    def test_relative_path(self):
        relative_path = self.file_manager.relative_path(os.path.join(self.directory, self.FILE_NAME))
        self.assertEqual(relative_path, self.FILE_NAME)

    def test_get_file(self):
        file = self.file_manager.get_file(self.FILE_NAME, self.subdirectory)
        if file:
            content_str = file.decode('utf-8')
            self.assertEqual(content_str, self.FILE_CONTENT)
        else:
            self.fail('File not found')

    def test_get_checksum(self):
        checksum = self.file_manager.get_checksum(self.FILE_NAME, self.subdirectory)
        self.assertEqual(checksum, self.CHECKSUM)

    def test_list_files(self):
        files = self.file_manager.list_files()
        self.assertEqual(len(files), 2)
        self.assertEqual(files[0], os.path.join(self.directory, self.FILE_NAME))

    def test_list_files_subdirectory(self):
        files = self.file_manager.list_files(self.subdirectory)
        self.assertEqual(len(files), 1)
        self.assertEqual(files[0], os.path.join(self.directory, self.subdirectory, self.FILE_NAME))

    def tearDown(self):
        shutil.rmtree(self.directory)