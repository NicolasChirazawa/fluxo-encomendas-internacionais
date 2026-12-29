from decimal import Decimal

from domain.invoice.invoice_enum import InvoiceStatus

from infra.helper.format_price_number import format_price_number

class ProductInvoice:
    def __init__(self):
        self.invoicePrice  = None
        self.invoiceStatus = InvoiceStatus.NO_DATA

class ProductInvoiceBuild:
    def __init__(self):
        self._productInvoice = ProductInvoice()

    def setInvoicePrice(self, invoice_price):
        self._productInvoice.invoicePrice  = invoice_price
        self.updateStatus(InvoiceStatus.COMPLETED)
        return self

    def setPurchaseInvoicePrice(self, purchase_price, purchase_tax):
        full_purchase_price               = Decimal(purchase_price) + Decimal(purchase_tax)
        self._productInvoice.invoicePrice = format_price_number(full_purchase_price)
        return self

    def updateStatus (self, invoiceStatus):
        self._productInvoice.invoiceStatus = invoiceStatus
        return self

    def updateStatusDescription (self):
        self._productInvoice.invoiceStatus = self._productInvoice.invoiceStatus.value
        return self

    def validate (self):

        if self._productInvoice.invoiceStatus   == InvoiceStatus.NO_DATA:
            return

        elif self._productInvoice.invoiceStatus == InvoiceStatus.COMPLETED:
            self.validateFloatValue("invoicePrice")

        else:
            raise ValueError("Invalid 'ProductPurchase' status error: " + self._productInvoice.invoiceStatus)

    def build(self):
        self.validate()
        self.updateStatusDescription()
        return self._productInvoice.__dict__

    def validateFloatValue (self, nameProperty):
        propertyValue = getattr(self._productInvoice, nameProperty)

        try:
            propertyValue = float(propertyValue)
        except:
            raise ValueError("The property '" + nameProperty + "' needs to be an int/float value, the value is: " + self._productInvoice[nameProperty])
