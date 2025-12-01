import boto3
import botocore.exceptions

class S3:
    '''
    S3 client for uploading and downloading files using custom SHA256 checksums
    '''

    def __init__(self, s3_client: boto3.client, bucket_name: str):
        self.s3_client = s3_client
        self.bucket = bucket_name

    def put_file(self, file_path, key, checksum: str) -> bool:
        '''
        Uploads a file to S3 and sets the checksum metadata
        '''
        with open(file_path, 'rb') as file:
            response = self.s3_client.put_object(
                Bucket=self.bucket,
                Key=key,
                Body=file,
                ChecksumAlgorithm='SHA256',
                ChecksumSHA256=checksum)

        return response['ResponseMetadata']['HTTPStatusCode'] == 200

    def get_checksum(self, key):
        '''
        Gets the checksum of a file from S3
        '''
        response = self.s3_client.get_object(Bucket=self.bucket, Key=key)
        return response['ChecksumSHA256']

    def get_file(self, key, checksum: str) -> bytes:
        '''
        Gets a file from S3 and verifies the checksum
        '''
        try:
            response = self.s3_client.get_object(
                Bucket=self.bucket,
                Key=key,
                ChecksumMode='ENABLED'
            )
            if response['ResponseMetadata']['HTTPStatusCode'] != 200:
                return False
            if response['ChecksumSHA256'] != checksum:
                return False
            return response['Body'].read()
        except botocore.exceptions.ClientError as e:
            print(e)
            return False

    def update_file(self, file_path, key, checksum_old: str, checksum_new: str) -> bool:
        pass # TODO