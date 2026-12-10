import pandas as pd
from pathlib import Path

from infra.excel.create_tab.create_tab_factory import CreateTabFactory
from infra.enum.compilation                    import Compilation

class Spreadsheet:
    def __init__(self):
        self.compilation   = ""
        self.fileName      = ""
        self.fileExtension = ".xlsx"
        self.path          = ""
        self.filePath      = ""
        self.tabs          = []

    def setCompilation (self, compilation):
        self.compilation = compilation
        return self

    def setFileName (self, file_name):
        self.fileName = file_name
        return self

    def setPath (self):
        output_folder = 'output'

        segmented_path = Path.cwd().parents[0]
        path      = segmented_path.joinpath(output_folder)
        self.path      = path

        return self

    def setFilePath (self):
        file_full_name = self.fileName + self.fileExtension
        file_path      = self.path.joinpath(file_full_name) 

        self.filePath = file_path

        print(self.filePath)
        return self

    def setTabs (
        self, 
        array_summary_data, 
        array_product_data, 
        array_product_purchase_data, 
        array_product_box_data, 
        array_product_ship_data, 
        array_product_tax_data, 
        array_product_delivery_data, 
        array_product_full_data
    ):

        tab_summary_data = CreateTabFactory().create(array_summary_data, "summary_data")
        self.tabs.append(tab_summary_data)

        if self.compilation == Compilation.SIMPLE or self.compilation == Compilation.FULL:
            tab_product_data          = CreateTabFactory().create(array_product_data,          "product_data" )
            tab_product_purchase_data = CreateTabFactory().create(array_product_purchase_data, "purchase_data")
            tab_product_box_data      = CreateTabFactory().create(array_product_box_data,      "box_data"     )
            tab_product_ship_data     = CreateTabFactory().create(array_product_ship_data,     "ship_data"    )
            tab_product_tax_data      = CreateTabFactory().create(array_product_tax_data,      "tax_data"     )
            tab_product_delivery_data = CreateTabFactory().create(array_product_delivery_data, "delivery_data")

            self.tabs.extend([tab_product_data, tab_product_purchase_data, tab_product_box_data, tab_product_ship_data, tab_product_tax_data, tab_product_delivery_data])

        if self.compilation == Compilation.COMPLETE or self.compilation == Compilation.FULL:
            tab_full_data = CreateTabFactory().create(array_product_full_data, "full_data")
            self.tabs.append(tab_full_data)

        return self

    def build (self):
        with pd.ExcelWriter(
            self.filePath,
            engine="openpyxl"
        ) as writer:

            for tab in self.tabs:
                tab.dataframe.to_excel(
                    writer,
                    sheet_name=tab.tabName,
                    index=False
                )

        return