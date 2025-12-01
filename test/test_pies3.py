import os
import shutil
import unittest
import src.pies3 as pies3
import src.file_manager as file_manager
import src.s3_manager as s3_manager
import src.crypto_manager as crypto_manager
from moto import mock_aws
import boto3

@mock_aws
class TestPies3(unittest.TestCase):

    FILE_NAME = 'test.txt'
    FILE_PATH = os.path.join(os.path.dirname(__file__), FILE_NAME)
    DIRECTORY = os.path.join(os.path.dirname(__file__), 'test')
    FILE_CONTENT = 'test-content'
    FILE_CHECKSUM = '0a3666a0710c08aa6d0de92ce72beeb5b93124cce1bf3701c9d6cdeb543cb73e'

    def setUp(self):
        # S3 setup
        self.s3_client = boto3.client('s3', region_name='us-east-1')
        self.s3_client.create_bucket(Bucket='test-bucket')

        # Local objects
        self.s3_manager = s3_manager.S3(self.s3_client, 'test-bucket')
        self.file_manager = file_manager.FileManager(self.DIRECTORY)
        self.crypto_manager = crypto_manager.CryptoManager(crypto_manager.CryptoManager.generate_key())

        # Test objects
        os.makedirs(self.DIRECTORY, exist_ok=True)
        shutil.copy(self.FILE_PATH, os.path.join(self.DIRECTORY, self.FILE_NAME))
        self.s3_manager.put_file(self.FILE_PATH, self.FILE_NAME, self.FILE_CHECKSUM)

        self.pies3 = pies3.Pies3(self.file_manager, self.s3_manager, self.crypto_manager)

    def test_compare_checksum(self):
        result = self.pies3.compare_checksum(self.FILE_NAME)
        self.assertEqual(result, True)

    def tearDown(self):
        shutil.rmtree(self.DIRECTORY)