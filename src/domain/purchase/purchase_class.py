from decimal import Decimal

from infra.helper.add_leading_zero_to_number import add_leading_zero_to_number
from infra.helper.format_price_number        import format_price_number
from infra.exchange_rate.exchange_rate_class import ExchangeRateBuild

from .purchase_enum import PurchaseStatus

class ProductPurchase:
    def __init__(self):
        self.purchaseCountry            = None
        self.purchasePlace              = None
        self.purchaseOriginCurrency     = None
        self.purchaseCurrency           = None
        self.purchasePaymentDate        = None
        self.purchaseCurrencyPrice      = None
        self.purchaseCurrencyServiceTax = None
        self.purchaseCurrencyLocalShip  = None
        self.purchasePaymentMethod      = None
        self.purchaseQuote              = None
        self.purchasePrice              = None
        self.purchaseStatus             = PurchaseStatus.NO_DATA

class ProductPurchaseBuild:
    def __init__(self):
        self._productPurchase = ProductPurchase()

    def setPurchaseCountry (self, purchase_country):
        self._productPurchase.purchaseCountry = purchase_country
        return self

    def setPurchasePlace (self, purchase_place):
        self._productPurchase.purchasePlace = purchase_place
        return self

    def setPurchaseOriginCurrency (self, purchase_origin_currency):
        self._productPurchase.purchaseOriginCurrency = purchase_origin_currency
        return self

    def setPurchaseCurrency (self, purchase_currency):
        self._productPurchase.purchaseCurrency = purchase_currency
        return self

    def setPurchasePaymentDate (self, purchase_payment_date):
        self._productPurchase.purchasePaymentDate = purchase_payment_date
        return self

    def setPurchaseCurrencyPrice (self, purchase_currency_price):
        self._productPurchase.purchaseCurrencyPrice = format_price_number(purchase_currency_price)
        self.updateStatus(PurchaseStatus.AWAITING_PAYMENT)

        return self

    def setPurchaseCurrencyServiceTax (self, purchase_currency_service_tax):
        if purchase_currency_service_tax == None and self._productPurchase.purchaseStatus == PurchaseStatus.AWAITING_PAYMENT:
            return self

        self._productPurchase.purchaseCurrencyServiceTax = format_price_number(purchase_currency_service_tax)
        return self

    def setPurchaseCurrencyLocalShip (self, purchase_currency_local_ship):
        if purchase_currency_local_ship == None and self._productPurchase.purchaseStatus == PurchaseStatus.AWAITING_PAYMENT:
            return self
        
        self._productPurchase.purchaseCurrencyLocalShip = format_price_number(purchase_currency_local_ship)
        return self

    def setPurchasePaymentMethod (self, purchase_payment_method):
        self._productPurchase.purchasePaymentMethod = purchase_payment_method
        return self

    def setPurchaseQuote(self):
        exchangeRateData = (
            ExchangeRateBuild()
            .setDate(self._productPurchase.purchasePaymentDate)
            .setOriginCurrency(self._productPurchase.purchaseOriginCurrency)
            .setShipCurrency(self._productPurchase.purchaseCurrency)
            .setExchangeRate()
            .build()
        )

        self._productPurchase.purchaseQuote = add_leading_zero_to_number(exchangeRateData.exchangeRate, places=exchangeRateData.decimalPlaces)
        return self

    def setPurchasePrice(self):
        # Payment method can apply tax in the future
        # (https://github.com/NicolasChirazawa/fluxo-encomendas-internacionais/issues/23)

        calculate_price = ((
                self._productPurchase.purchaseCurrencyPrice      + 
                self._productPurchase.purchaseCurrencyServiceTax +
                self._productPurchase.purchaseCurrencyLocalShip
            ) * self._productPurchase.purchaseQuote 
        ) 

        self._productPurchase.purchasePrice = format_price_number(calculate_price)
        self.updateStatus(PurchaseStatus.COMPLETED)

        return self

    def updateStatus (self, purchaseStatus):
        self._productPurchase.purchaseStatus = purchaseStatus
        return self

    def updateStatusDescription (self):
        self._productPurchase.purchaseStatus = self._productPurchase.purchaseStatus.value
        return self

    def build(self):
        self.validate()
        self.updateStatusDescription()

        return self._productPurchase.__dict__

    def validate (self):
        if self._productPurchase.purchaseStatus == PurchaseStatus.NO_DATA:
            return
        
        elif self._productPurchase.purchaseStatus == PurchaseStatus.AWAITING_PAYMENT:
            self.validateNonEmptyValues(["purchaseCountry", "purchasePlace", "purchaseCurrencyPrice"])
            self.validateDecimalValues (["purchaseCurrencyPrice"]                                    )

        elif self._productPurchase.purchaseStatus == PurchaseStatus.COMPLETED:
            self.validateNonEmptyValues([
                "purchaseCountry",
                "purchasePlace", 
                "purchaseOriginCurrency",
                "purchaseCurrency", 
                "purchasePaymentDate", 
                "purchaseCurrencyPrice", 
                "purchaseCurrencyServiceTax", 
                "purchasePaymentMethod", 
                "purchaseQuote", 
                "purchasePrice"
            ]),
            self.validateDecimalValues(["purchasePrice", "purchaseCurrencyServiceTax", "purchaseQuote", "purchaseCurrencyLocalShip"])

        else:
            raise ValueError("Invalid 'ProductPurchase' status error: " + self._productPurchase.purchaseStatus)

    def validateDecimalValues (self, nameProperties):

        for nameProperty in nameProperties:
            propertyValue = getattr(self._productPurchase, nameProperty)

        try:
            propertyValue = Decimal(propertyValue)
        except:
            raise ValueError("The property '" + nameProperty + "' needs to be a decimal value, the value is: " + self._productInvoice[nameProperty])

    def validateNonEmptyValues (self, nameProperties):

        for nameProperty in nameProperties:
            propertyValue = getattr(self._productPurchase, nameProperty)
            if not propertyValue:
                raise ValueError("The property '" + nameProperty + "' cannot be an empty value on the class 'ProductPurchase'")
