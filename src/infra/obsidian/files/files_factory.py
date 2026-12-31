import os

from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language           import read_language_JSON

from infra.obsidian.enum.file_types import FileTypes
from infra.helper.search_value_dict import search_value_dict_conflict
from infra.helper.clean_name_ascii  import clean_name_ascii

from .markdown.markdown_factory import MarkdownFactory
from .canvas.create_canvas      import CanvasBuilder

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])

class ObsidianFileFactory:

    def create (self, file_type, data, path):
        if file_type == FileTypes.MARKDOWN_PRODUCT:
            self.createProductMarkdown(data, path)

        if file_type == FileTypes.MARKDOWN_BOX:
            self.createBoxMarkdowns(data, path)

        elif file_type == FileTypes.CANVAS:
            self.createCanvas(data, path)

        else:
            ValueError("Invalid file type on file factory")

    def createProductMarkdown (self, product_data, path):
        folder_product_name = clean_name_ascii(product_data["infoName"])
        folder_product_path = path.joinpath(folder_product_name)

        key        = ["boxStatus"]
        box_status = search_value_dict_conflict(product_data, key)
        has_box    = box_status == LANGUAGE_JSON["STATUS"]["BOX"]["COMPLETED"]

        if has_box:
            try:
                key             = ["boxCode"]
                folder_box_name = search_value_dict_conflict (product_data, key)
                folder_box_path = path.joinpath(folder_box_name)

                has_box_folder  = os.path.isdir(folder_box_path)
                if not has_box_folder:
                    os.mkdir(folder_box_path)
            except:
                OSError("Wasn't possible to create the Obsidian 'box' folder in the process creation of " + product_data["infoName"])

            folder_product_path = folder_box_path.joinpath(folder_product_name)

        try:
            os.mkdir(folder_product_path) 
        except:
            OSError("Wasn't possible to create the Obsidian 'product' folder in the process creation of " + product_data["infoName"])

        MarkdownFactory().create(product_data, folder_product_path, "info"    )
        MarkdownFactory().create(product_data, folder_product_path, "purchase")
        
        if has_box:       
            MarkdownFactory().create(product_data, folder_product_path, "ship")
            MarkdownFactory().create(product_data, folder_product_path, "tax")
        return
    
    def createBoxMarkdowns (self, box_data, path):

        box_title = list(box_data)[0]
        folder_box_path = path.joinpath(box_title)

        MarkdownFactory().create(box_data, folder_box_path, "box")
        return

    def createCanvas(self, obsdian_dir_name, obsidian_output_path):

        obsidian_dir_full_path = os.path.join(obsidian_output_path, obsdian_dir_name)
        
        (
            CanvasBuilder()
            .setPath(obsidian_dir_full_path)
            .setTitle()
            .setDescription(obsidian_dir_full_path, obsdian_dir_name)
            .build()
        )
        return
