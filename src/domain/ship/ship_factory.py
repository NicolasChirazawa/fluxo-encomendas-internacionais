from domain.ship.ship_class import ProductShipBuild
from src.infra.helper.search_value_dict import search_value_dict_valid

class ProductShipFactory:
    def create(self, box_info):

        key = ["FRETE"]
        has_shippment = search_value_dict_valid(box_info, key)

        if not has_shippment:
            return (
                ProductShipBuild()
                .build()
            )

        keys = ["FRETE", "Data_do_Frete"]
        has_date_shippment = search_value_dict_valid(box_info, keys)

        if not has_date_shippment:
            return (
                ProductShipBuild()
                .setShipDateLimit(box_info["FRETE"]["Data_Limite_Pagamento"])
                .build()
            )

        return (
            ProductShipBuild()
            .setShipDateLimit(box_info["FRETE"]["Data_Limite_Pagamento"])
            .setShipCountry(box_info["FRETE"]["Pais_Local"])
            .setShipDate(box_info["FRETE"]["Data_do_Frete"])
            .setShipCurrencyPrice(box_info["FRETE"]["PAGAMENTO"]["Preco"], box_info["PRODUTOS"])
            .setShipCurrencyServiceTax(box_info["FRETE"]["PAGAMENTO"]["Taxa"], box_info["PRODUTOS"])
            .setShipPaymentMethod(box_info["FRETE"]["PAGAMENTO"]["Metodo_Pagamento"])
            .setShipQuote()
            .setShipPrice()
            .build()
        )
