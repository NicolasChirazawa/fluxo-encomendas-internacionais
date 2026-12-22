class ProductInvoice:
    def __init__(self):
        self.invoicePrice = None

class ProductInvoiceBuild:
    def __init__(self):
        self._productInvoice = ProductInvoice()

    def setInvoicePrice(self, invoice_price):
        self._productInvoice.invoicePrice  = invoice_price
        return self

    def setPurchaseInvoicePrice(self, purchase_price, purchase_tax):
        full_purchase_price = float(purchase_price) + float(purchase_tax)

        self._productInvoice.invoicePrice  = full_purchase_price
        return self

    def build(self):
        self.validate()
        return self._productInvoice.__dict__

    def validate (self):
        self.validateFloatValue("invoicePrice")

    def validateFloatValue (self, nameProperty):
        propertyValue = getattr(self._productInvoice, nameProperty)

        try:
            propertyValue = float(propertyValue)
        except:
            raise ValueError("The property '" + nameProperty + "' needs to be an int/float value, the value is: " + self._productInvoice[nameProperty])
