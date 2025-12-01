import os
import shutil
import unittest
import src.file_manager as file_manager

class TestFileManager(unittest.TestCase):

    CHECKSUM = '0a3666a0710c08aa6d0de92ce72beeb5b93124cce1bf3701c9d6cdeb543cb73e'
    FILE_CONTENT = 'test-content'

    def setUp(self):
        current_dir = os.path.dirname(__file__)
        self.directory = os.path.join(current_dir, 'test')
        self.subdirectory = 'subdir'
        self.file_manager = file_manager.FileManager(self.directory)

        os.makedirs(os.path.join(self.directory, self.subdirectory), exist_ok=True)
        src_path = os.path.join(current_dir, 'test.txt')
        dst_path = os.path.join(self.directory, self.subdirectory, 'test.txt')
        shutil.copy(src_path, dst_path)

    def test_get_file(self):
        file = self.file_manager.get_file('test.txt', self.subdirectory)
        if file:
            content_str = file.decode('utf-8')
            self.assertEqual(content_str, self.FILE_CONTENT)
        else:
            self.fail('File not found')

    def test_get_checksum(self):
        checksum = self.file_manager.get_checksum('test.txt', self.subdirectory)
        self.assertEqual(checksum, self.CHECKSUM)

    def tearDown(self):
        shutil.rmtree(self.directory)