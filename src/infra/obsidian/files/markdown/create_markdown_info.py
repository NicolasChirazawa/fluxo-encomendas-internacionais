from html import escape

from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language import read_language_JSON

from infra.helper.clean_name_ascii import clean_name_ascii
from infra.obsidian.files.template.template_factory import TemplateFactory

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])

class MarkdownInfo:
    def __init__(self):
        self.path        = ""
        self.title       = ""
        self.description = ""
        self.extension   = ".md"

class MarkdownInfoBuilder:
    def __init__(self):
        self._markdownInfo = MarkdownInfo()

    def setPath (self, path):
        self._markdownInfo.path = path
        return self

    def setTitle (self):
        title = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["INFO"]["TITLE"]
        self._markdownInfo.title = title

        return self

    def setDescription (self, data):
    
        description = self.replace_variables (data)
        self._markdownInfo.description = self.create_template(description, data)
            
        return self

    def replace_variables (self, data):

        description = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["INFO"]["STATUS"]["BASE"]
        description = "\n".join(description)
        
        values = {
            "productName": data["productName"] or None,
        }

        for name, value in values.items():
            description = description.replace("${" + name + "}", escape(str(value)))

        description = description.split("\n")
        return description

    def create_template (self, description, data):
        
        template_model = "Info"
        description = TemplateFactory().create(template_model, description, data)
        return description

    def build(self):
        title  = self._markdownInfo.title + self._markdownInfo.extension
        description = self._markdownInfo.description

        file = self._markdownInfo.path.joinpath(title)

        with open(file, "w", encoding="utf-8") as f:
            f.write(description)

