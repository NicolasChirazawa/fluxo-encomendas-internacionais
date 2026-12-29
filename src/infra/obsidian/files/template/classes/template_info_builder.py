from html import escape

from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language           import read_language_JSON
from infra.obsidian.files.template.read_template import read_template_JSON

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])
TEMPLATE_JSON      = read_template_JSON()

class TemplateInfo:
    def __init__(self):
        self.description = None
        self.template    = None

class TemplateInfoBuilder:
    def __init__(self):
        self._templateInfo = TemplateInfo()

    def setTemplate(self, data):
        self._templateInfo.template = TEMPLATE_JSON["INFO"]["BASE"]
        return self

    def setDescription(self, description):
        self._templateInfo.description = description
        return self

    def build (self):
        template = self._templateInfo.template.copy()

        start_pattern = "${"
        line_name     = "line_"
        line_number   =  1
        end_pattern   = "}"

        loop = 0

        for line in template:
            pattern = start_pattern + line_name + str(line_number) + end_pattern
            has_pattern = line.find(pattern)
            
            if has_pattern != -1:
                template[loop] = template[loop].replace("${" + line_name + str(line_number) + "}", escape(str(self._templateInfo.description[line_number - 1])))
                line_number += 1

            loop += 1

        template = "\n".join(template)
        return template
 