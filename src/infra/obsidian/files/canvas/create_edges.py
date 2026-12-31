from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language import read_language_JSON

from infra.obsidian.files.canvas.helper.generate_code import generate_id

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])

BOX_TITLE = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["BOX"]["TITLE"]
NOT_FOUND = -1

class NodeTree:
    def __init__(self):
        self.nodeTree = {}
        self.hasBox   = False

class Edge:
    def __init__(self):
        self.id       = generate_id()
        self.fromNode = ""
        self.fromSide = "right"
        self.toNode   = ""
        self.toSide   = "left"

class EdgesBuilder:
    def __init__(self):
        self._struct = NodeTree()
        self._edges  = []

    def setStruct (self, nodes):
        for node in nodes:
            node_data = self.getNodeData(node)

            if node_data["box"] and node_data["file"].find(BOX_TITLE) == NOT_FOUND:

                if not node_data["box"] in self._struct.nodeTree:
                    self._struct.nodeTree[node_data["box"]] = {}

                if not node_data["item"] in self._struct.nodeTree[node_data["box"]]:
                    self._struct.nodeTree[node_data["box"]][node_data["item"]] = {}

                self._struct.nodeTree[node_data["box"]][node_data["item"]][node_data["file"]] = {
                    "file": node_data["file"],
                    "id"  : node_data["id"],
                }

            elif node_data["file"].find(BOX_TITLE) == NOT_FOUND:

                if not node_data["item"] in self._struct.nodeTree:
                    self._struct.nodeTree[node_data["item"]] = {}

                self._struct.nodeTree[node_data["item"]][node_data["file"]] = {
                    "file": node_data["file"],
                    "id"  : node_data["id"],
                }

            else:
                self._struct.hasBox = True

                if not node_data["box"] in self._struct.nodeTree:
                    self._struct.nodeTree[node_data["box"]] = {}

                self._struct.nodeTree[node_data["box"]][node_data["file"]] = {
                    "file": node_data["file"],
                    "id"  : node_data["id"],
                }

        return self

    def setEdges (self):
        has_box = self._struct.hasBox

        base = list(self._struct.nodeTree.keys())[0]
        dirs = self._struct.nodeTree[base]

        INFO     = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["INFO"]    ["TITLE"] + ".md"
        PURCHASE = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["PURCHASE"]["TITLE"] + ".md"
        BOX      = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["BOX"]     ["TITLE"] + ".md"
        SHIP     = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["SHIP"]    ["TITLE"] + ".md"
        TAX      = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["TAX"]     ["TITLE"] + ".md"

        if has_box:
            for dir in dirs:
                box_dir = dirs[dir]

                if not "file" in box_dir:

                    self.setEdge(INFO,     box_dir,  PURCHASE, box_dir)
                    self.setEdge(PURCHASE, box_dir,  BOX,      dirs   )
                    self.setEdge(BOX,      dirs,     SHIP,     box_dir)
                    self.setEdge(SHIP,     box_dir,  TAX,      box_dir)

        else:
            if INFO in dirs and PURCHASE in dirs:

                self.setEdge(INFO, dirs, PURCHASE, dirs)

        return self

    def getNodeData (self, node):
        node_data = {
            "box" : None,
            "item": None,
            "file": None,
            "id"  : node["id"],
        }

        parts = node["file"].split("/")

        has_box = parts[-1].find(BOX_TITLE) != NOT_FOUND

        if len(parts) == 2 and not has_box:
            node_data["item"] = parts[0]
            node_data["file"] = parts[1]

        elif len(parts) == 2:
            node_data["box"]  = parts[0]
            node_data["file"] = parts[1]

        elif len(parts) == 3:
            node_data["box"]  = parts[0]
            node_data["item"] = parts[1]
            node_data["file"] = parts[2]

        else:
            raise ValueError("teste")

        return node_data

    def setEdge (self, parameter_1, dir_1, parameter_2, dir_2):
        if parameter_1 in dir_1 and parameter_2 in dir_2:
            edge = Edge()
            edge.fromNode = dir_1[parameter_1]["id"]
            edge.toNode   = dir_2[parameter_2]["id"]

            self._edges.append(edge.__dict__)
            return
        else:
            return None

    def build (self):
        return self._edges