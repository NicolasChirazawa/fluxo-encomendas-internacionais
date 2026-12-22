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
        self.purchaseCurrencyServiceTax = 0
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
        self._productPurchase.purchaseCurrencyPrice = purchase_currency_price
        self._productPurchase.purchaseStatus = PurchaseStatus.AWAITING_PAYMENT
        return self

    def setPurchaseCurrencyServiceTax (self, purchase_currency_service_tax):
        self._productPurchase.purchaseCurrencyServiceTax = purchase_currency_service_tax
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

        self._productPurchase.purchaseQuote = exchangeRateData.exchangeRate
        return self

    def setPurchasePrice(self):
        # Payment method can apply tax in the future
        # (https://github.com/NicolasChirazawa/fluxo-encomendas-internacionais/issues/23)

        calculate_price = ((                            
            int(self._productPurchase.purchaseCurrencyPrice) + 
            int(self._productPurchase.purchaseCurrencyServiceTax)
            ) * self._productPurchase.purchaseQuote 
        ) 

        self._productPurchase.purchasePrice = round(calculate_price, 2)
        self._productPurchase.purchaseStatus = PurchaseStatus.COMPLETED
        return self

    def updateStatus (self, purchaseStatus):
        self._productPurchase.purchaseStatus = purchaseStatus
        return self

    def updateStatusDescription (self):
        self._productPurchase.purchaseStatus = self._productPurchase.purchaseStatus.value
        return self

    def build(self):
        self.updateStatus(self._productPurchase.purchaseStatus)
        self.validate()
        self.updateStatusDescription()

        return self._productPurchase.__dict__

    def validate (self):
        if self._productPurchase.purchaseStatus == PurchaseStatus.NO_DATA:
            return
        
        elif self._productPurchase.purchaseStatus == PurchaseStatus.AWAITING_PAYMENT:
            self.validateNonEmptyValues(["purchaseCountry", "purchasePlace", "purchaseCurrencyPrice"])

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
            ])

        else:
            raise ValueError("Invalid 'ProductPurchase' status error: " + self._productPurchase.purchaseStatus)

    def validateNonEmptyValues (self, nameProperties):

        for nameProperty in nameProperties:
            propertyValue = getattr(self._productPurchase, nameProperty)
            if not propertyValue:
                raise ValueError("The property '" + nameProperty + "' cannot be an empty value on the class 'ProductPurchase'")
