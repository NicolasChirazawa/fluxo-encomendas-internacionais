from domain.ship.ship_class import ProductShipBuild
from src.infra.helper.search_value_dict import search_value_dict_valid

class ProductShipFactory:
    def create(self, box_info):

        key = ["SHIP"]
        has_shippment = search_value_dict_valid(box_info, key)

        if not has_shippment:
            return (
                ProductShipBuild()
                .build()
            )

        keys = ["SHIP", "shipmment_date"]
        has_date_shippment = search_value_dict_valid(box_info, keys)

        if not has_date_shippment:
            return (
                ProductShipBuild()
                .setShipCountry  (box_info["SHIP"]["shipmment_country"] )
                .setShipDateLimit(box_info["SHIP"]["limit_payment_date"])
                .build()
            )

        return (
            ProductShipBuild()
            .setShipCountry           (box_info["SHIP"]["shipmment_country"]                     )
            .setShipDateLimit         (box_info["SHIP"]["limit_payment_date"]                    )
            .setShipOriginCurrency    (box_info["SHIP"]["origin_currency"]                       )
            .setShipCurrency          (box_info["SHIP"]["purchase_currency"]                     )
            .setShipDate              (box_info["SHIP"]["shipmment_date"]                        )
            .setShipCurrencyPrice     (box_info["SHIP"]["PAYMENT"]["price"], box_info["PRODUCTS"])
            .setShipCurrencyServiceTax(box_info["SHIP"]["PAYMENT"]["tax"],   box_info["PRODUCTS"])
            .setShipPaymentMethod     (box_info["SHIP"]["PAYMENT"]["payment_method"]             )
            .setShipQuote()
            .setShipPrice()
            .build()
        )
