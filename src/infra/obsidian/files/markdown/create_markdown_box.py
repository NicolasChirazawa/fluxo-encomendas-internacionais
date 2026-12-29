from html import escape

from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language import read_language_JSON

from infra.enum.country_currency_symbol import CurrencySymbol
from infra.helper.clean_name_ascii import clean_name_ascii

from infra.obsidian.files.template.read_template import read_template_JSON
from infra.obsidian.files.template.template_factory import TemplateFactory

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])
TEMPLATE_JSON      = read_template_JSON()

class MarkdownBox:
    def __init__(self):
        self.path        = ""
        self.title       = ""
        self.description = ""
        self.extension   = ".md"

class MarkdownBoxBuilder:
    def __init__(self):
        self._markdownBox = MarkdownBox()

    def setPath (self, path):
        self._markdownBox.path = path
        return self

    def setTitle (self):
        title = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["BOX"]["TITLE"]
        self._markdownBox.title = title

        return self

    def setDescription (self, data):
        description = self.replace_variables (data)
        self._markdownBox.description = self.create_template(description, data)

        return self
    
    def replace_variables (self, data):
        box_name     = next(iter(data))
        box_products = data[box_name]

        item_template = TEMPLATE_JSON["BOX"]["ITEM"]

        box_items = "".join(
            item_template.replace("${item}", escape(str(product["productName"])))
            for product in box_products.values()
        )

        values = {
            "boxName"  : escape(str(box_name)),
            "boxAmount": str(len(box_products)),
            "boxItems" : box_items
        }

        lines       = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["BOX"]["STATUS"]["BASE"]
        description = "\n".join(lines)

        for name, value in values.items():
            description = description.replace("${" + name + "}", value)

        return description.split("\n")

    def create_template (self, description, data):
        
        template_model = "box"
        description = TemplateFactory().create(template_model, description, data)
        return description

    def build(self):
        title  = self._markdownBox.title + self._markdownBox.extension
        description = self._markdownBox.description

        file = self._markdownBox.path.joinpath(title)

        with open(file, "w", encoding="utf-8") as f:
            f.write(description)
