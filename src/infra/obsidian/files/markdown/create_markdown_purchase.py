from html import escape

from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language import read_language_JSON

from infra.enum.country_currency_symbol import CurrencySymbol
from infra.helper.clean_name_ascii import clean_name_ascii

from infra.obsidian.files.template.template_factory import TemplateFactory

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])

class MarkdownPurchase:
    def __init__(self):
        self.path        = ""
        self.title       = ""
        self.description = ""
        self.extension   = ".md"

class MarkdownPurchaseBuilder:
    def __init__(self):
        self._markdownPurchase = MarkdownPurchase()

    def setPath (self, path):
        self._markdownPurchase.path = path
        return self

    def setTitle (self):
        title = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["PURCHASE"]["TITLE"]
        self._markdownPurchase.title = title

        return self

    def setDescription (self, data):
        description = self.replace_variables (data)
        self._markdownPurchase.description = self.create_template(description, data)

        return self

    def replace_variables (self, data):
        currency        = None
        origin_currency = None 
        price           = None
        service_tax     = None
        
        description = None

        if data["purchaseStatus"] == LANGUAGE_JSON["STATUS"]["PURCHASE"]["NO_DATA"]:
            description = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["PURCHASE"]["STATUS"]["NO_DATA"]


        elif data["purchaseStatus"] == LANGUAGE_JSON["STATUS"]["PURCHASE"]["AWAITING_PAYMENT"]:
            description = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["PURCHASE"]["STATUS"]["AWAITING_PAYMENT"]

            currency        = CurrencySymbol[data["purchaseCurrency"].upper()].value
            origin_currency = getattr(CurrencySymbol.__members__.get(currency), "value", "—")
            price           = data["purchaseCurrencyPrice"     ] or "—"
            service_tax     = data["purchaseCurrencyServiceTax"] or "—"
            local_ship      = data["purchaseCurrencyLocalShip" ] or "—"
            
        elif data["purchaseStatus"] == LANGUAGE_JSON["STATUS"]["PURCHASE"]["COMPLETED"]:
            description = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["PURCHASE"]["STATUS"]["COMPLETED"]

            currency        = CurrencySymbol[data["purchaseCurrency"]      .upper()].value
            origin_currency = CurrencySymbol[data["purchaseOriginCurrency"].upper()].value
            price           = data["purchaseCurrencyPrice"     ]
            service_tax     = data["purchaseCurrencyServiceTax"]
            local_ship      = data["purchaseCurrencyLocalShip" ]

        description = "\n".join(description)
        values = {
            "purchaseQuote"               : data["purchaseQuote"]         or None,
            "purchasePrice"               : data["purchasePrice"]         or None,
            "purchasePaymentDate"         : data["purchasePaymentDate"]   or None,
            "purchasePaymentMethod"       : data["purchasePaymentMethod"] or None,
            "purchaseCurrencySymbol"      : currency                             ,
            "purchaseOriginCurrencySymbol": origin_currency                      ,
            "purchaseCurrencyPrice"       : price                                ,
            "purchaseCurrencyServiceTax"  : service_tax                          ,
            "purchaseCurrencyLocalShip"   : local_ship                           ,
        }

        for name, value in values.items():
            description = description.replace("${" + name + "}", escape(str(value)))

        description = description.split("\n")
        return description

    def create_template (self, description, data):
        
        template_model = "Purchase"
        description = TemplateFactory().create(template_model, description, data)
        return description

    def build(self):
        title  = self._markdownPurchase.title + self._markdownPurchase.extension
        description = self._markdownPurchase.description

        file = self._markdownPurchase.path.joinpath(title)

        with open(file, "w", encoding="utf-8") as f:
            f.write(description)

