from html import escape

from application.configuration.read_configuration import read_configuration_JSON
from application.language.read_language import read_language_JSON

from infra.enum.country_currency_symbol import CurrencySymbol
from infra.helper.clean_name_ascii import clean_name_ascii

from infra.obsidian.files.template.template_factory import TemplateFactory

CONFIGURATION_JSON = read_configuration_JSON()
LANGUAGE_JSON      = read_language_JSON(CONFIGURATION_JSON["LOCALE"]["LANGUAGE"])

class MarkdownTax:
    def __init__(self):
        self.path        = ""
        self.title       = ""
        self.description = ""
        self.extension   = ".md"

class MarkdownTaxBuilder:
    def __init__(self):
        self._markdownTax = MarkdownTax()

    def setPath (self, path):
        self._markdownTax.path = path
        return self

    def setTitle (self):
        title = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["TAX"]["TITLE"]
        self._markdownTax.title = title

        return self

    def setDescription (self, data):
        description = self.replace_variables (data)
        self._markdownTax.description = self.create_template(description, data)

        return self

    def replace_variables (self, data):
        tax_item_price = None
        tax_box_price  = None 
        tax_box_total  = None
        tax_date_limit = None
        tax_date       = None
        tax_price      = None

        description = None

        if data["taxStatus"] == LANGUAGE_JSON["STATUS"]["TAX"]["NO_DATA"]:
            description = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["TAX"]["STATUS"]["NO_DATA"]


        elif data["taxStatus"] == LANGUAGE_JSON["STATUS"]["TAX"]["AWAITING_PAYMENT"]:
            description = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["PURCHASE"]["STATUS"]["AWAITING_PAYMENT"]

            currency_code = (data.get("taxCurrency") or "").upper()
            currency      = getattr(CurrencySymbol.__members__.get(currency_code), "value", "—")

            tax_item_price = data["taxItemPrice"] or "—"
            tax_box_price  = data["taxBoxPrice" ] or "—"
            tax_box_total  = data["taxBoxTotal" ] or "—"
            tax_date_limit = data["taxDateLimit"] or "—"
            tax_date       = data["taxDate"     ] or "—"
            tax_price      = data["taxPrice"    ] or "—"
            
        elif data["taxStatus"] == LANGUAGE_JSON["STATUS"]["TAX"]["COMPLETED"]:
            description = LANGUAGE_JSON["OUTPUT"]["OBSIDIAN"]["ARCHIVES"]["TAX"]["STATUS"]["COMPLETED"]

            currency       = CurrencySymbol[data["taxCurrency"].upper()].value
            tax_item_price = data["taxItemPrice"]
            tax_box_price  = data["taxBoxPrice" ]
            tax_box_total  = data["taxBoxTotal" ]
            tax_date_limit = data["taxDateLimit"]
            tax_date       = data["taxDate"     ]
            tax_price      = data["taxPrice"    ]

        description = "\n".join(description)
        values = {
            "taxItemPrice": tax_item_price,
            "taxBoxPrice" : tax_box_price ,
            "taxBoxTotal" : tax_box_total ,
            "taxDateLimit": tax_date_limit,
            "taxDate"     : tax_date      ,
            "taxPrice"    : tax_price     ,
            "taxCurrency" : currency      ,
        }

        for name, value in values.items():
            description = description.replace("${" + name + "}", escape(str(value)))

        description = description.split("\n")
        return description

    def create_template (self, description, data):
        
        template_model = "Tax"
        description = TemplateFactory().create(template_model, description, data)
        return description

    def build(self):
        title  = self._markdownTax.title + self._markdownTax.extension
        description = self._markdownTax.description

        file = self._markdownTax.path.joinpath(title)

        with open(file, "w", encoding="utf-8") as f:
            f.write(description)
