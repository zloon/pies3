import os
import hashlib

class FileManager:
    '''
    File manager for reading and writing files
    '''

    def __init__(self, directory_path: str):
        self.directory = directory_path

    def __get_path(self, subdirectory: str = None, filename: str = None) -> str:
        path = self.directory
        if subdirectory:
            path = os.path.join(path, subdirectory)
        
        if filename:
            path = os.path.join(path, filename)
        return path

    def relative_path(self, path: str) -> str:
        '''
        Returns the relative path of a file
        '''
        return os.path.relpath(path, self.directory)

    def get_file(self, filename: str, subdirectory: str = None) -> bytes:
        '''
        Gets a file from the local storage
        '''
        file_path = self.__get_path(subdirectory=subdirectory, filename=filename)
        try:
            with open(file_path, 'rb') as file:
                return file.read()
        except Exception as e:
            raise e

    def get_checksum(self, filename: str, subdirectory: str = None) -> str:
        '''
        Calculates the checksum of a file in the local storage
        '''
        file_path = self.__get_path(subdirectory=subdirectory, filename=filename)
        checksum = hashlib.sha256()
        with open(file_path, 'rb') as file:
            for chunk in iter(lambda: file.read(1024 * 1024), b''):
                checksum.update(chunk)

        return checksum.hexdigest()

    def list_files(self, subdirectory: str = None) -> list[str]:
        '''
        Lists all files in a directory
        '''
        files = []
        if subdirectory:
            path = self.__get_path(subdirectory=subdirectory)
        else:
            path = self.directory

        for path, _, filenames in os.walk(path):
            for filename in filenames:
                files.append(os.path.join(path, filename))
        return files

    def put_file(self, filename: str, content: bytes, subdirectory: str = '') -> bool:
        pass # TODO

    def delete_file(self, filename: str, subdirectory: str) -> bool:
        pass # TODO
