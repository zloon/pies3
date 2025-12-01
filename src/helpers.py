

class Encrypt:

    def __init__(self, public_key):
        pass

    def encrypt(self, file_path):
        pass


class Checksum:
    def __init__(self,
        algorithm: str = "SHA-256",
        s3: S3 = None,
        local_storage: LocalStorage = None
    ):
        self.algorithm = algorithm
        self.s3 = s3

    def get_checksum_local(self, file_path):
        pass

    def get_checksum_s3(self, file_path):
        if not self.s3:
            raise ValueError("S3 is not set")

        return self.s3.get_checksum(file_path)