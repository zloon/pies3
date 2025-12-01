class PieS3:

    def __init__(self, file_manager: FileManager):
        self.file_manager = file_manager
        self.s3 = S3()
        self.encrypt = Encrypt()

    def run(self):
        pass

    def compare_checksum(self, filename: str):
        pass
    
    def sync_directory(self, directory_path: str, direction: Literal['up', 'down'] = 'up'):
        pass
    
    def encrypt_and_upload_file(self, file_path: str):
        pass

    def download_and_decrypt_file(self, bucket_name: str, key: str):
        pass