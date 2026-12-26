import os

class folder_helper:
    selected_folder = ""

    def __init__(self, folder_path):
        self.selected_folder = folder_path

    def folder_exists(self):
        return os.path.isdir(self.selected_folder)

    def list_subfolders(self):
        with os.scandir(self.selected_folder) as entries:
            return sorted(entry.path for entry in entries if entry.is_dir())