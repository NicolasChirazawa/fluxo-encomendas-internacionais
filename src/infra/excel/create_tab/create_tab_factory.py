from .classes.create_tab_summary_data    import TabSummaryDataBuild
from .classes.create_tab_full_data_class import TabFullDataBuild
from .classes.create_tab_product_data    import TabProcuctDataBuilder
from .classes.create_tab_purchase_data   import TabPurchaseDataBuilder
from .classes.create_tab_invoice_data    import TabInvoiceDataBuilder
from .classes.create_tab_box_data        import TabBoxDataBuilder
from .classes.create_tab_ship_data       import TabShipDataBuilder
from .classes.create_tab_tax_data        import TabTaxDataBuilder
from .classes.create_tab_delivery_data   import TabDeliveryDataBuilder

from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language           import read_language_JSON

from enum import Enum

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])

class Tab(Enum):
    SUMMARY_DATA  = LANGUAGE_JSON["OUTPUT"]["SPREADSHEET"]["SUMMARY_DATA"] ["TAB_NAME"]
    FULL_DATA     = LANGUAGE_JSON["OUTPUT"]["SPREADSHEET"]["FULL_DATA"]    ["TAB_NAME"]
    PRODUCT_DATA  = LANGUAGE_JSON["OUTPUT"]["SPREADSHEET"]["PRODUCT_DATA"] ["TAB_NAME"]
    PURCHASE_DATA = LANGUAGE_JSON["OUTPUT"]["SPREADSHEET"]["PURCHASE_DATA"]["TAB_NAME"]
    INVOICE_DATA  = LANGUAGE_JSON["OUTPUT"]["SPREADSHEET"]["INVOICE_DATA"] ["TAB_NAME"]
    BOX_DATA      = LANGUAGE_JSON["OUTPUT"]["SPREADSHEET"]["BOX_DATA"]     ["TAB_NAME"]
    SHIP_DATA     = LANGUAGE_JSON["OUTPUT"]["SPREADSHEET"]["SHIP_DATA"]    ["TAB_NAME"]
    TAX_DATA      = LANGUAGE_JSON["OUTPUT"]["SPREADSHEET"]["TAX_DATA"]     ["TAB_NAME"]
    DELIVERY_DATA = LANGUAGE_JSON["OUTPUT"]["SPREADSHEET"]["DELIVERY_DATA"]["TAB_NAME"]

class CreateTabFactory:
    def create(self, data, tab):

        try:
            enum_tab = Tab[tab.upper()]
        except KeyError:
            raise ValueError("Invalid 'Excel tab' value")

        tab_data = None

        if enum_tab == Tab.SUMMARY_DATA:
            tab_data = TabSummaryDataBuild()
            
        elif enum_tab == Tab.FULL_DATA:
            tab_data = TabFullDataBuild()

        elif enum_tab == Tab.PRODUCT_DATA:
            tab_data = TabProcuctDataBuilder()

        elif enum_tab == Tab.PURCHASE_DATA:
            tab_data = TabPurchaseDataBuilder()

        elif enum_tab == Tab.INVOICE_DATA:
            tab_data = TabInvoiceDataBuilder()

        elif enum_tab == Tab.BOX_DATA:
            tab_data = TabBoxDataBuilder()

        elif enum_tab == Tab.SHIP_DATA:
            tab_data = TabShipDataBuilder()

        elif enum_tab == Tab.TAX_DATA:
            tab_data = TabTaxDataBuilder()

        elif enum_tab == Tab.DELIVERY_DATA:
            tab_data = TabDeliveryDataBuilder()    

        tab_data = (
            tab_data
            .setType(enum_tab.name)
            .setTabName(enum_tab.value)
            .setDataframe(data)
            .build()
        )
            
        return tab_data
