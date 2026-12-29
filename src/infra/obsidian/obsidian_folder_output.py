import os
from pathlib import Path

from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language           import read_language_JSON

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])

class ObsidianFolderOutput:
    def __init__(self):
        self.folderName = ""
        self.path       = "" 

    def setFolderName (self, folder_name):
        self.folderName = folder_name
        return self

    def setPath (self):
        output_folder = LANGUAGE_JSON["OUTPUT"]["FOLDER_NAME"]

        segmented_path = Path.cwd().parents[0]
        path           = segmented_path.joinpath(output_folder)
        self.path      = path

        return self

    def build (self):        
        try:
            full_folder_path = self.path.joinpath(self.folderName)
            os.mkdir(full_folder_path)
        except:
            OSError("Wasn't possible to create the 'Obsidian' folder")

        return self
    