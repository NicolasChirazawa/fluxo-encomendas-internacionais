from .tax_enum import TaxStatus
from .helper.calculate_product_invoice_price_list import calculate_product_invoice_price_list
from .helper.weighted_average_product_box_price   import weighted_average_product_box_price

from infra.helper.search_value_dict   import search_value_dict_valid
from infra.helper.format_price_number import format_price_number

class ProductTax:
    def __init__(self):
        self.taxDateLimit = None
        self.taxDate      = None
        self.taxPrice     = None
        self.taxItemPrice = None
        self.taxBoxPrice  = None
        self.taxBoxTotal  = None
        self.taxCurrency  = None
        self.taxStatus    = TaxStatus.NO_DATA

class ProductTaxBuild:
    def __init__(self):
        self._productTax = ProductTax()

    def setTaxDateLimit (self, tax_date_limit):        
        self._productTax.taxDateLimit = tax_date_limit
        self.updateStatus(TaxStatus.AWAITING_PAYMENT)
        return self
    
    def setTaxDate (self, tax_date):        
        self._productTax.taxDate = tax_date
        self.updateStatus(TaxStatus.COMPLETED)
        return self

    def setTaxCurrency (self, currency):        
        self._productTax.taxCurrency = currency
        return self

    def setTaxPrice (self, box_info, product_code, product_list):

        tax_payment = search_value_dict_valid(box_info, ["TAX", "tax_payment"])
        if tax_payment is None and self._productTax.taxStatus == TaxStatus.AWAITING_PAYMENT:
            return self

        # Existe um erro bem infeliz mas muito específico no cenário onde uma caixa tenha mais de uma moeda base, causando problema na soma, nesse sentido, é necessário converter a uma moeda padrão antes de realizar as somas.
        # https://github.com/NicolasChirazawa/fluxo-encomendas-internacionais/issues/22
        product_price                 = calculate_product_invoice_price_list([product_code], product_list)
        self._productTax.taxItemPrice = format_price_number                 (product_price               )

        product_box_sum_price        = calculate_product_invoice_price_list(box_info["PRODUCTS"], product_list)
        self._productTax.taxBoxPrice = format_price_number                 (product_box_sum_price             )
        self._productTax.taxBoxTotal = format_price_number                 (tax_payment                       )
       
        tax_price                 = weighted_average_product_box_price(product_price, product_box_sum_price, tax_payment)
        self._productTax.taxPrice = format_price_number               (tax_price                                        )

        return self

    def updateStatus (self, tax_status):
        self._productTax.taxStatus = tax_status
        return self

    def updateStatusDescription (self):
        self._productTax.taxStatus = self._productTax.taxStatus.value
        return self
 
    def build (self):
        self.validate()
        self.updateStatusDescription()

        return self._productTax.__dict__

    def validate (self):
        if self._productTax.taxStatus == TaxStatus.NO_DATA:
            return
        
        elif self._productTax.taxStatus == TaxStatus.AWAITING_PAYMENT:
            self.validateNonEmptyValues(["taxDateLimit"])

        elif self._productTax.taxStatus == TaxStatus.COMPLETED:
            self.validateNonEmptyValues(["taxDateLimit", "taxDate", "taxPrice"])

        else:
            raise ValueError("Invalid 'ProductTax' status error: " + self._productTax.taxStatus)

    def validateNonEmptyValues (self, nameProperties):

        for nameProperty in nameProperties:
            propertyValue = getattr(self._productTax, nameProperty)

            if not propertyValue:
                raise ValueError("The property '" + nameProperty + "' cannot be an empty value on the class 'ProductTax'")
