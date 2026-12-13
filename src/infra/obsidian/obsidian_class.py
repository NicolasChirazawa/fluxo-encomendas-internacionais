from pathlib import Path

class ObsidianFolder:
    def __init__(self):
        self.folderName = ""
        self.boxCodes   = []

    def setFolderName (self, folder_name):
        self.folderName = folder_name
        return self

    def setBoxCode (self, array_box):

        for box in array_box:
            box_code = box.code
            self.boxCodes.append(box_code)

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