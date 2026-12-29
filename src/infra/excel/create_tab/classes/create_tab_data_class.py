from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language import read_language_JSON

from infra.excel.spreadsheet_template import SpreadsheetTemplateBuild

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])

class TabFullData:
    def __init__(self):
        self.type = ""
        self.tabName = ""
        self.newOrderColumns = [            
            "boxCode", 
            "infoName", 
            "infoLink", 
            "infoBrand",
            "infoLine", 
            "infoScale",
            "purchaseCountry",
            "purchasePlace",
            "purchasePaymentMethod", 
            "purchaseCurrency",
            "purchaseCurrencyPrice", 
            "purchaseCurrencyServiceTax",
            "purchaseCurrencyLocalShip",
            "purchasePaymentDate", 
            "purchaseQuote", 
            "purchaseOriginCurrency",
            "purchasePrice",
            "purchaseStatus",
            "invoicePrice",
            "boxStatus",
            "shipDateLimit", 
            "shipCountry",
            "shipPaymentMethod",
            "shipCurrency",  
            "shipCurrencyPrice", 
            "shipCurrencyServiceTax",  
            "shipDate",
            "shipQuote", 
            "shipOriginCurrency",
            "shipPrice", 
            "shipStatus",
            "taxDateLimit", 
            "taxDate", 
            "taxPrice", 
            "taxStatus",
            "deliveryDate",
            "deliveryStatus",
        ] 
        self.dataframe = ""

class TabDataBuild:
    def __init__(self):
        self._tabFullData = TabFullData()

    def setType (self, type):
        self._tabFullData.type = type
        return self

    def setTabName (self, tabName):
        self._tabFullData.tabName = tabName
        return self

    def setDataframe (self, data):
        self._tabFullData.dataframe = (
            SpreadsheetTemplateBuild()
            .setSpreadsheetTemplate(data)
            .order(self._tabFullData.newOrderColumns)
            .rename(LANGUAGE_JSON["OUTPUT"]["SPREADSHEET"][self._tabFullData.type]["COLUMNS"])
            .build()
        )
        return self

    def build(self):
        return self._tabFullData
