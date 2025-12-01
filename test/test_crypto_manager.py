import base64
import os
import unittest
import src.crypto_manager as crypto_manager

class TestCryptoManager(unittest.TestCase):

    KEY = base64.urlsafe_b64encode(os.urandom(32))
    MESSAGE = b'my-message'

    def setUp(self):
        self.crypto_manager = crypto_manager.CryptoManager(self.KEY)

    def test_encrypt(self):
        encrypted = self.crypto_manager.encrypt(self.MESSAGE)
        self.assertNotEqual(encrypted, self.MESSAGE)

    def test_decrypt(self):
        encrypted = self.crypto_manager.encrypt(self.MESSAGE)

        decrypted = self.crypto_manager.decrypt(encrypted)
        self.assertEqual(decrypted, self.MESSAGE)
    
    def test_generate_key(self):
        key = crypto_manager.CryptoManager.generate_key()
        self.assertEqual(len(key), 44)