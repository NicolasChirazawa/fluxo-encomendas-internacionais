import os
from infra.json.read_json import readJSON 

def read_template_JSON ():
    TEMPLATE_JSON = readJSON(
        os.path.join(
            os.path.abspath(""),
            "infra", 
            "obsidian",
            "files",
            "template",
            "template.json"
        )
    )
    return TEMPLATE_JSON