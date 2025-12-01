from cryptography.fernet import Fernet

class CryptoManager:

    def __init__(self, key: bytes):
        self.fernet = Fernet(key)

    def encrypt(self, bytes: bytes) -> bytes:
        return self.fernet.encrypt(bytes)

    def decrypt(self, bytes: bytes) -> bytes:
        return self.fernet.decrypt(bytes)
    
    @staticmethod
    def generate_key() -> bytes:
        return Fernet.generate_key()