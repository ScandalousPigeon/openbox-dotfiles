import os
import shutil

def delete_directory_contents(directory):
    if not os.path.exists(directory):
        raise FileNotFoundError("directory does not exist")

def copy_and_move_contents(source, destination):
    pass