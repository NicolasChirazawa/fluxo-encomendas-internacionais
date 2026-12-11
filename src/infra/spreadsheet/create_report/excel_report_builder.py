import pandas as pd
from pathlib import Path

class ExcelReportBuilder:
    def __init__(self):
        self._tabs    = []
        self.fileName = ""
        self.path     = ""
        self.filePath = ""

    def addTabs(self, tabs):
        self._tabs.extend(tabs)
        return self

    def addFileName(self, file_name):
        self.fileName = file_name
        return self

    def addPath(self):
        output_folder = 'output'

        full_path  = Path.cwd().parents[0]
        final_path = full_path.joinpath(output_folder)
        self.path  = final_path

        return self

    def addFilePath(self):
        extension = ".xlsx"

        file_full = self.fileName + extension
        file_path = self.path.joinpath(file_full) 

        self.filePath =  file_path
        return self

    def build(self):
        with pd.ExcelWriter(
            self.filePath,
            engine="openpyxl"
        ) as writer:

            for tab in self._tabs:
                tab.dataframe.to_excel(
                    writer,
                    sheet_name=tab.tabName,
                    index=False
                )

        return