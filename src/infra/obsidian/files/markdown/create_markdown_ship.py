from html import escape

from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language import read_language_JSON

from infra.enum.country_currency_symbol import CurrencySymbol
from infra.helper.clean_name_ascii import clean_name_ascii

from infra.obsidian.files.template.template_factory import TemplateFactory

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])

class MarkdownShip:
    def __init__(self):
        self.path        = ""
        self.title       = ""
        self.description = ""
        self.extension   = ".md"

class MarkdownShipBuilder:
    def __init__(self):
        self._markdownShip = MarkdownShip()

    def setPath (self, path):
        self._markdownShip.path = path
        return self

    def setTitle (self):
        title = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["SHIP"]["TITLE"]
        self._markdownShip.title = title

        return self

    def setDescription (self, data):

        description = self.replace_variables (data)
        self._markdownShip.description = self.create_template(description, data)

        return self

    def replace_variables (self, data):
        ship_currency        = None
        origin_currency      = None
        ship_box_price       = None
        ship_box_service_tax = None
        ship_box_amount      = None
        ship_price           = None
        
        description = None

        if data["shipStatus"] == LANGUAGE_JSON["STATUS"]["SHIP"]["NO_DATA"]:
            description = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["SHIP"]["STATUS"]["NO_DATA"]

        elif data["shipStatus"] == LANGUAGE_JSON["STATUS"]["SHIP"]["AWAITING_PAYMENT"]:
            description = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["SHIP"]["STATUS"]["AWAITING_PAYMENT"]

            ship_currency_code = (data.get("shipCurrency") or "").upper()
            ship_currency      = getattr(CurrencySymbol.__members__.get(ship_currency_code), "value", "—")

            origin_currency_code = (data.get("shipOriginCurrency") or "").upper()
            origin_currency      = getattr(CurrencySymbol.__members__.get(origin_currency_code), "value", "—")

            ship_box_price       = data["shipBoxPrice"]      or "—"
            ship_box_service_tax = data["shipBoxServiceTax"] or "—"
            ship_box_amount      = data["shipBoxAmount"]     or "—"
            ship_price           = data["shipPrice"]         or "—"
            
        elif data["shipStatus"] == LANGUAGE_JSON["STATUS"]["SHIP"]["COMPLETED"]:
            description = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["SHIP"]["STATUS"]["COMPLETED"]

            ship_currency   = CurrencySymbol[data["shipCurrency"]      .upper()].value
            origin_currency = CurrencySymbol[data["shipOriginCurrency"].upper()].value
            
            ship_box_price       = data["shipBoxPrice"]
            ship_box_service_tax = data["shipBoxServiceTax"]
            ship_box_amount      = data["shipBoxAmount"]
            ship_price           = data["shipPrice"]

        description = "\n".join(description)
        values = {
            "shipDateLimit"           : data["shipDateLimit"] or None,
            "shipQuote"               : data["shipQuote"]     or None,
            "shipDate"                : data["shipDate"]      or None,
            "shipPrice"               : ship_price                   ,
            "shipCurrencySymbol"      : ship_currency                ,
            "shipOriginCurrencySymbol": origin_currency              ,
            "shipBoxPrice"            : ship_box_price               ,
            "shipBoxServiceTax"       : ship_box_service_tax         ,
            "shipBoxAmount"           : ship_box_amount              ,
        }

        for name, value in values.items():
            description = description.replace("${" + name + "}", escape(str(value)))

        description = description.split("\n")
        return description

    def create_template (self, description, data):
        
        template_model = "Ship"
        description = TemplateFactory().create(template_model, description, data)
        return description

    def build(self):
        title  = self._markdownShip.title + self._markdownShip.extension
        description = self._markdownShip.description

        file = self._markdownShip.path.joinpath(title)

        with open(file, "w", encoding="utf-8") as f:
            f.write(description)
