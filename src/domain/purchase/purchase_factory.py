from .purchase_class import ProductPurchaseBuild
from src.infra.helper.search_value_dict import search_value_dict_valid

class PurchaseDataFactory:
    def create(self, product_info):

        key = ["PURCHASE"]
        has_purchase = search_value_dict_valid(product_info, key)

        if not has_purchase:
            return (
                ProductPurchaseBuild()
                .build()
            )

        keys = ["PURCHASE", "payment_date"]
        has_date_purchase = search_value_dict_valid(product_info, keys)

        if not has_date_purchase:
            ORIGIN_CURRENCY      = search_value_dict_valid(product_info, ["PURCHASE", "origin_currency"]      )
            PURCHASE_PAYMENT_TAX = search_value_dict_valid(product_info, ["PURCHASE", "PAYMENT", "tax"]       )
            PURCHASE_LOCAL_SHIP  = search_value_dict_valid(product_info, ["PURCHASE", "PAYMENT", "local_ship"])

            return (
                ProductPurchaseBuild()
                .setPurchaseCountry            (product_info["PURCHASE"]["purchase_country"] )
                .setPurchasePlace              (product_info["PURCHASE"]["purchase_place"]   )
                .setPurchaseOriginCurrency     (ORIGIN_CURRENCY                              )
                .setPurchaseCurrency           (product_info["PURCHASE"]["purchase_currency"])
                .setPurchaseCurrencyPrice      (product_info["PURCHASE"]["PAYMENT"]["price"] )
                .setPurchaseCurrencyServiceTax (PURCHASE_PAYMENT_TAX                         )
                .setPurchaseCurrencyLocalShip  (PURCHASE_LOCAL_SHIP                          )
                .build()
            )
        
        return (
            ProductPurchaseBuild()
                .setPurchaseCountry           (product_info["PURCHASE"]["purchase_country"]         )
                .setPurchasePlace             (product_info["PURCHASE"]["purchase_place"]           )
                .setPurchaseOriginCurrency    (product_info["PURCHASE"]["origin_currency"]          )
                .setPurchaseCurrency          (product_info["PURCHASE"]["purchase_currency"]        )
                .setPurchasePaymentDate       (product_info["PURCHASE"]["payment_date"]             )
                .setPurchaseCurrencyPrice     (product_info["PURCHASE"]["PAYMENT"]["price"]         )
                .setPurchaseCurrencyServiceTax(product_info["PURCHASE"]["PAYMENT"]["tax"]           )
                .setPurchaseCurrencyLocalShip (product_info["PURCHASE"]["PAYMENT"]["local_ship"]    )
                .setPurchasePaymentMethod     (product_info["PURCHASE"]["PAYMENT"]["payment_method"])
                .setPurchaseQuote()
                .setPurchasePrice()
                .build()
            )
