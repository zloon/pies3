import boto3
from moto import mock_aws
import unittest
import src.s3_manager as s3_manager

@mock_aws
class TestS3(unittest.TestCase):

    FILE_PATH = 'test/test.txt'
    FILE_CONTENT = 'test-content'
    KEY = 'test-file.txt'
    CHECKSUM = 'test-checksum'

    def setUp(self):
        self.s3_client = boto3.client('s3', region_name='us-east-1')
        self.s3_client.create_bucket(Bucket='test-bucket')
        self.s3 = s3_manager.S3(self.s3_client, 'test-bucket')

    def test_put_file(self):
        put = self.s3.put_file(self.FILE_PATH, self.KEY, self.CHECKSUM)
        self.assertEqual(put, True)

    def test_get_checksum(self):
        self.s3.put_file(self.FILE_PATH, self.KEY, self.CHECKSUM)
        checksum = self.s3.get_checksum(self.KEY)
        self.assertEqual(checksum, self.CHECKSUM)

    def test_get_file(self):
        self.s3.put_file(self.FILE_PATH, self.KEY, self.CHECKSUM)

        file = self.s3.get_file(self.KEY, self.CHECKSUM)
        if file:
            content_str = file.decode('utf-8')
            self.assertEqual(content_str, self.FILE_CONTENT)
        else:
            self.fail('File not found')
