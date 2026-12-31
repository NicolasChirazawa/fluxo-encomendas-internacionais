import os
from pathlib import Path, PurePosixPath

from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language import read_language_JSON

from infra.obsidian.files.canvas.helper.generate_code import generate_id

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])

NOT_FOUND = -1

class Node:
    def __init__(self):
        self.id     = generate_id()
        self.type   = "file"
        self.file   = ""
        self.x      = ""
        self.y      = ""
        self.width  = 480 
        self.height = 640

class NodeBuilder:
    def __init__(self):
        self._node = Node()

    def setFile (self, box_path, file):
        self._node.file = str(PurePosixPath(box_path, file))
        return self

    def setX (self, file): 
        X_BASE = 680

        if file.find(LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["INFO"]["TITLE"]) != NOT_FOUND:
            self._node.x = X_BASE * 0

        elif file.find(LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["PURCHASE"]["TITLE"]) != NOT_FOUND:
            self._node.x = X_BASE * 1

        elif file.find(LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["BOX"]["TITLE"]) != NOT_FOUND:
            self._node.x = X_BASE * 2

        elif file.find(LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["SHIP"]["TITLE"]) != NOT_FOUND:
            self._node.x = X_BASE * 3

        elif file.find(LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["TAX"]["TITLE"]) != NOT_FOUND:
            self._node.x = X_BASE * 4

        else:
            raise ValueError("Invalid 'file' error: " + file)

        return self

    def setY (self, line_amount, file, obsidian_dir_full_path):
        Y_HEIGHT = 940
    
        if file.find(LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["BOX"]["TITLE"]) == NOT_FOUND:
            self._node.y = Y_HEIGHT * line_amount
        else:
            sum = 0

            box_dirs = os.listdir(obsidian_dir_full_path)

            for box in box_dirs:
                box_dir = os.path.join(obsidian_dir_full_path, box)
                
                if Path(box_dir).is_dir():
                    sum += 1

            self._node.y = ((Y_HEIGHT * (sum - 1)) / 2)

        return self

    def build (self):
        return self._node.__dict__
