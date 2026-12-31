import os
import json
from pathlib import Path, PurePosixPath

from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language           import read_language_JSON

from infra.obsidian.files.canvas.create_node  import NodeBuilder
from infra.obsidian.files.canvas.create_edges import EdgesBuilder

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])

class Canvas:
    def __init__(self):
        self.path        = ""
        self.title       = ""
        self.description = ""
        self.extension   = ".canvas"
        self.nodes       = []
        self.edges       = []

class CanvasBuilder:
    def __init__(self):
        self._canvas = Canvas()

    def setPath (self, path):
        self._canvas.path = path
        return self

    def setTitle (self):
        title = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["CANVAS"]["TITLE"]
        self._canvas.title = title

        return self

    def setDescription (self, obsidian_dir_full_path, obsdian_dir_name):
        line_amount = 0

        box_dirs = os.listdir(obsidian_dir_full_path)

        for box in box_dirs:
            box_dir = os.path.join(obsidian_dir_full_path, box)
            
            if Path(box_dir).is_dir():
                box_path  = PurePosixPath(obsdian_dir_name, box)
                box_files = os.listdir(box_dir)

                self.createNode(box_path, box_files, line_amount, '')
                line_amount += 1

            else:
                self.createNode(obsdian_dir_name, [box], line_amount, obsidian_dir_full_path)

        self.createEdge()

        description = { "nodes": self._canvas.nodes, "edges": self._canvas.edges }
        self._canvas.description = description

        return self

    def createNode (self, box_path, files, line_amount, obsidian_dir_full_path):
        for file in files:

            node = (
                NodeBuilder()
                .setFile(box_path, file)
                .setX   (file)
                .setY   (line_amount, file, obsidian_dir_full_path)
                .build  ()
            )
            self._canvas.nodes.append(node)

    def createEdge (self):
        edges = (
            EdgesBuilder()
            .setStruct(self._canvas.nodes)
            .setEdges()
            .build()
        )
        self._canvas.edges = edges

    def build(self):
        title       = self._canvas.title + self._canvas.extension
        
        description = self._canvas.description
        description = json.dumps(description, indent = 4, sort_keys=True)

        file = os.path.join(self._canvas.path, title)

        with open(file, "w", encoding="utf-8") as f:
            f.write(description)
