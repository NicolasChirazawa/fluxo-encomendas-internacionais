from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language import read_language_JSON

from infra.excel.spreadsheet_template import SpreadsheetTemplateBuild

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])
class TabInvoiceData:
    def __init__(self):
        self.type = ""
        self.tabName = ""
        self.newOrderColumns = [
            "boxCode", 
            "productName",
            "invoicePrice"
        ]
        self.dataframe = ""

class TabInvoiceDataBuilder:
    def __init__(self):
        self._tabInvoiceData = TabInvoiceData()

    def setType (self, type):
        self._tabInvoiceData.type = type
        return self

    def setTabName (self, tabName):
        self._tabInvoiceData.tabName = tabName
        return self

    def setDataframe (self, data):
        self._tabInvoiceData.dataframe = (
            SpreadsheetTemplateBuild()
            .setSpreadsheetTemplate(data)
            .order(self._tabInvoiceData.newOrderColumns)
            .rename(LANGUAGE_JSON["OUTPUT"]["SPREADSHEET"][self._tabInvoiceData.type]["COLUMNS"])
            .build()
        )
        return self

    def build(self):
        return self._tabInvoiceData
