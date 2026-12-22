from .tax_enum import TaxStatus

from .helper.calculate_product_invoice_price_list import calculate_product_invoice_price_list
from .helper.weighted_average_product_box_price   import weighted_average_product_box_price

class ProductTax:
    def __init__(self):
        self.taxDateLimit = None
        self.taxDate      = None
        self.taxPrice     = 0
        self.taxStatus    = TaxStatus.NO_DATA

class ProductTaxBuild:
    def __init__(self):
        self._productTax = ProductTax()

    def setDateLimit (self, tax_date_limit):        
        self._productTax.taxDateLimit = tax_date_limit
        self._productTax.taxStatus = TaxStatus.AWAITING_PAYMENT
        return self
    
    def setTaxDate (self, tax_date):        
        self._productTax.taxDate = tax_date
        self._productTax.taxStatus = TaxStatus.COMPLETED
        return self

    def setTaxPrice (self, box_info, product_code, product_list):
        product_price                      = calculate_product_invoice_price_list([product_code], product_list)
        product_box_sum_price              = calculate_product_invoice_price_list(box_info["PRODUCTS"], product_list)
        weigthed_average_tax_product_value = weighted_average_product_box_price (product_price, product_box_sum_price, box_info["TAX"]["tax_payment"])

        self._productTax.taxPrice = weigthed_average_tax_product_value
        return self

    def updateStatus (self, tax_status):
        self._productTax.taxStatus = tax_status
        return self

    def updateStatusDescription (self):
        self._productTax.taxStatus = self._productTax.taxStatus.value
        return self

    def build (self):
        self.updateStatus(self._productTax.taxStatus)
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
