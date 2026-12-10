from .purchase_class import ProductPurchaseBuild
from src.infra.helper.search_value_dict import search_value_dict_valid

class PurchaseDataFactory:
    def create(self, product_info):

        key = ["COMPRA"]
        has_purchase = search_value_dict_valid(product_info, key)

        print(has_purchase)

        if not has_purchase:
            return (
                ProductPurchaseBuild()
                .build()
            )

        keys = ["COMPRA", "Data_do_Pagamento"]
        has_date_purchase = search_value_dict_valid(product_info, keys)

        if not has_date_purchase:
            return (
                ProductPurchaseBuild()
                .setPurchasePlace(product_info["COMPRA"]["Local_da_Compra"])
                .setPurchaseCountry(product_info["COMPRA"]["Pais_Local"])
                .setPurchaseCurrencyPrice(product_info["COMPRA"]["Custos"]["Preco"])
                .build()
            )
        
        return (
            ProductPurchaseBuild()
                .setPurchasePlace(product_info["COMPRA"]["Local_da_Compra"])
                .setPurchaseCountry(product_info["COMPRA"]["Pais_Local"])
                .setPurchasePaymentDate(product_info["COMPRA"]["Data_do_Pagamento"])
                .setPurchaseCurrencyPrice(product_info["COMPRA"]["PAGAMENTO"]["Preco"])
                .setPurchaseCurrencyServiceTax(product_info["COMPRA"]["PAGAMENTO"]["Taxa"])
                .setPurchasePaymentMethod(product_info["COMPRA"]["PAGAMENTO"]["Metodo_Pagamento"])
                .setPurchaseQuote()
                .setPurchasePrice()
                .build()
            )
