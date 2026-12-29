from decimal import Decimal

from infra.exchange_rate.exchange_rate_class import ExchangeRateBuild
from domain.ship.ship_enum import ShipStatus 

from infra.helper.format_price_number        import format_price_number
from infra.helper.add_leading_zero_to_number import add_leading_zero_to_number
from infra.helper.fraction_product_box_price import fraction_product_box_price

class ProductShip:
    def __init__(self):
        self.shipCountry            = None
        self.shipDateLimit          = None
        self.shipOriginCurrency     = None
        self.shipCurrency           = None
        self.shipDate               = None
        self.shipCurrencyPrice      = None
        self.shipCurrencyServiceTax = None
        self.shipPaymentMethod      = None
        self.shipQuote              = None
        self.shipPrice              = None
        self.shipBoxPrice           = None
        self.shipBoxServiceTax      = None
        self.shipBoxAmount          = None
        self.shipStatus             = ShipStatus.NO_DATA

class ProductShipBuild:
    def __init__(self):
        self._productShip = ProductShip()

    def setShipCountry (self, ship_country):        
        self._productShip.shipCountry = ship_country
        return self

    def setShipDateLimit (self, ship_date_limit):        
        self._productShip.shipDateLimit = ship_date_limit
        self.updateStatus(ShipStatus.AWAITING_PAYMENT)
        return self

    def setShipOriginCurrency (self, ship_origin_currency):        
        self._productShip.shipOriginCurrency = ship_origin_currency
        return self

    def setShipCurrency (self, ship_currency):        
        self._productShip.shipCurrency = ship_currency
        return self

    def setShipDate (self, ship_date):
        self._productShip.shipDate = ship_date
        self.updateStatus(ShipStatus.COMPLETED)
        return self

    def setShipCurrencyPrice (self, ship_currency_price, product_list):
        if ship_currency_price == None and self._productShip.shipStatus == ShipStatus.AWAITING_PAYMENT:
            return self
        
        product_amout = len(product_list)
        new_ship_currency_price = fraction_product_box_price(ship_currency_price, product_amout)

        self._productShip.shipBoxAmount     = product_amout
        self._productShip.shipBoxPrice      = format_price_number(ship_currency_price)
        self._productShip.shipCurrencyPrice = format_price_number(new_ship_currency_price)
        return self

    def setShipCurrencyServiceTax (self, ship_currency_service_tax, product_list):
        if ship_currency_service_tax == None and self._productShip.shipStatus == ShipStatus.AWAITING_PAYMENT:
            return self

        product_amout = len(product_list)
        new_currency_service_tax = fraction_product_box_price(ship_currency_service_tax, product_amout)

        self._productShip.shipBoxAmount          = product_amout
        self._productShip.shipBoxServiceTax      = format_price_number(ship_currency_service_tax)
        self._productShip.shipCurrencyServiceTax = format_price_number(new_currency_service_tax)
        return self

    def setShipPaymentMethod (self, ship_payment_method):
        self._productShip.shipPaymentMethod = ship_payment_method
        return self

    def setShipQuote (self):
        exchange_rate_data = (
            ExchangeRateBuild()
            .setDate(self._productShip.shipDate)
            .setOriginCurrency(self._productShip.shipOriginCurrency)
            .setShipCurrency(self._productShip.shipCurrency)
            .setExchangeRate()
            .build()
        )

        self._productShip.shipQuote = add_leading_zero_to_number (exchange_rate_data.exchangeRate, places=exchange_rate_data.decimalPlaces)

        return self

    def setShipPrice (self):
        # Payment method can apply tax in the future
        # (https://github.com/NicolasChirazawa/fluxo-encomendas-internacionais/issues/23)

        calculate_price = ((                            
            self._productShip.shipCurrencyPrice + 
            self._productShip.shipCurrencyServiceTax
            ) * self._productShip.shipQuote 
        ) 
        self._productShip.shipPrice = format_price_number(calculate_price)

        return self

    def updateStatus (self, shipStatus):
        self._productShip.shipStatus = shipStatus
        return self

    def updateStatusDescription (self):
        self._productShip.shipStatus = self._productShip.shipStatus.value
        return self

    def build (self):
        self.validate()
        self.updateStatusDescription()

        return self._productShip.__dict__

    def validate (self):
        if self._productShip.shipStatus == ShipStatus.NO_DATA:
            return
        
        elif self._productShip.shipStatus == ShipStatus.AWAITING_PAYMENT:
            self.validateNonEmptyValues(["shipDateLimit", "shipCountry"])

        elif self._productShip.shipStatus == ShipStatus.COMPLETED:
            self.validateNonEmptyValues([
                "shipCountry",
                "shipDateLimit", 
                "shipCountry", 
                "shipDate", 
                "shipCurrencyPrice", 
                "shipPaymentMethod", 
                "shipPaymentMethod", 
                "shipQuote", 
                "shipPrice"
            ])

        else:
            raise ValueError("Invalid 'ProductShip' status error: " + self._productShip.shipStatus)

    def validateNonEmptyValues (self, nameProperties):
        for nameProperty in nameProperties:
            propertyValue = getattr(self._productShip, nameProperty)
            if not propertyValue:
                raise ValueError("The property '" + nameProperty + "' cannot be an empty value on the class 'ProductShip'")
