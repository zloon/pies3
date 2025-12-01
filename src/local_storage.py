import os
import hashlib

class LocalStorage:
    '''
    Local storage client for reading and writing files
    '''

    def __init__(self, directory_path: str):
        self.directory = directory_path

    def __get_path(self, filename: str, subdirectory: str = '') -> str:
        return os.path.join(self.directory, subdirectory, filename)

    def get_file(self, filename: str, subdirectory: str = '') -> bytes:
        '''
        Gets a file from the local storage
        '''
        file_path = self.__get_path(filename, subdirectory)
        try:
            with open(file_path, 'rb') as file:
                return file.read()
        except Exception as e:
            raise e

    def get_checksum(self, filename: str, subdirectory: str = '') -> str:
        '''
        Calculates the checksum of a file in the local storage
        '''
        file_path = self.__get_path(filename, subdirectory)
        checksum = hashlib.sha256()
        with open(file_path, 'rb') as file:
            for chunk in iter(lambda: file.read(1024 * 1024), b''):
                checksum.update(chunk)

        return checksum.hexdigest()

    def put_file(self, filename: str, content: bytes, subdirectory: str = '') -> bool:
        '''
        Puts a file in the local storage
        '''
        file_path = self.__get_path(filename, subdirectory)
        try:
            with open(file_path, 'wb') as file:
                file.write(content)
        except Exception as e:
            raise e

        return True

    def delete_file(self, filename: str, subdirectory: str) -> bool:
        '''
        Deletes a file from the local storage
        '''
        file_path = self.__get_path(filename, subdirectory)
        try:
            os.remove(file_path)
        except Exception as e:
            raise e

        return True
