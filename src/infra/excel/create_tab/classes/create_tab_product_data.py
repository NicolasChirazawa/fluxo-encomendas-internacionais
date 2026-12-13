from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language import read_language_JSON

from infra.excel.spreadsheet_template import SpreadsheetTemplateBuild

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])

class TabProductData:
    def __init__(self):
        self.type = ""
        self.tabName = ""
        self.newOrderColumns = [
            "code", 
            "figureName", 
            "mfcLink", 
            "brand",
            "productLine", 
            "scale"
        ]
        self.dataframe = ""

class TabProcuctDataBuilder:
    def __init__(self):
        self._tabProductData = TabProductData()

    def setType (self, type):
        self._tabProductData.type = type
        return self

    def setTabName (self, tabName):
        self._tabProductData.tabName = tabName
        return self

    def setDataframe (self, data):
        self._tabProductData.dataframe = (
            SpreadsheetTemplateBuild()
            .setSpreadsheetTemplate(data)
            .order(self._tabProductData.newOrderColumns)
            .rename(LANGUAGE_JSON["OUTPUT"]["SPREADSHEET"][self._tabProductData.type]["COLUMNS"])
            .build()
        )
        return self

    def build(self):
        return self._tabProductData
