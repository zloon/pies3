import src.file_manager as file_manager
import src.s3_manager as s3_manager
import src.crypto_manager as crypto_manager

class Pies3:

    def __init__(self,
            files: file_manager.FileManager,
            s3: s3_manager.S3,
            crypto: crypto_manager.CryptoManager
        ):
        self.files = files
        self.s3 = s3
        self.crypto = crypto

    def run(self):
        pass

    def compare_checksum(self, file_path: str):
        '''
        Compares the checksum of a local file and
        an S3 object with the same path & name
        '''
        local_checksum = self.files.get_checksum(file_path)
        s3_checksum = self.s3.get_checksum(file_path)
        return local_checksum == s3_checksum

    def sync_directory(self, directory_path: str) -> bool:
        # TODO - implement down sync

        try:
            for file_path in self.files.list_files(directory_path):
                if not self.compare_checksum(file_path):
                    self.encrypt_and_upload_file(file_path)
        except Exception as e:
            print(f"Error syncing directory {directory_path}: {e}")
            return False
        return True

    def encrypt_and_upload_file(self, file_path: str):
        pass

    def download_and_decrypt_file(self, bucket_name: str, key: str):
        pass