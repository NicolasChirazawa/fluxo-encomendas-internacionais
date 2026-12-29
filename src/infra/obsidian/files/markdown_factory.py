from enum import Enum

from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language           import read_language_JSON

from .markdown.create_markdown_info     import MarkdownInfoBuilder
from .markdown.create_markdown_purchase import MarkdownPurchaseBuilder
from .markdown.create_markdown_box      import MarkdownBoxBuilder
from .markdown.create_markdown_ship     import MarkdownShipBuilder
from .markdown.create_markdown_tax      import MarkdownTaxBuilder

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])

class MarkdownFile (Enum):
    INFO     = "info"
    PURCHASE = "purchase"
    BOX      = "box"
    SHIP     = "ship"
    TAX      = "tax"

class MarkdownFactory:
    def create(self, product_data, path, markdown_type):
        markdown_archive = None
        
        try:
            markdown_type = MarkdownFile[markdown_type.upper()]
        except KeyError:
            raise ValueError("Invalid 'markdown' value")

        if markdown_type == MarkdownFile.INFO:
            markdown_archive = MarkdownInfoBuilder()

        elif markdown_type == MarkdownFile.PURCHASE:
            markdown_archive = MarkdownPurchaseBuilder()

        elif markdown_type == MarkdownFile.BOX:
            markdown_archive = MarkdownBoxBuilder()

        elif markdown_type == MarkdownFile.SHIP:
            markdown_archive = MarkdownShipBuilder()

        elif markdown_type == MarkdownFile.TAX:
            markdown_archive = MarkdownTaxBuilder()

        (
            markdown_archive
            .setPath(path)
            .setTitle()
            .setDescription(product_data)
            .build()
        )

        return
