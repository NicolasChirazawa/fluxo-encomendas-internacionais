from .invoice_class import ProductInvoiceBuild
from src.infra.helper.search_value_dict import search_value_dict_valid

class InvoiceDataFactory:
    def create(self, product_info):

        key = ["NOTA"]
        has_invoice = search_value_dict_valid(product_info, key)

        if not has_invoice:
            return (
                ProductInvoiceBuild()
                .setPurchaseInvoicePrice(product_info["COMPRA"]["PAGAMENTO"]["Preco"], product_info["COMPRA"]["PAGAMENTO"]["Taxa"])
                .build()
            )

        return (
            ProductInvoiceBuild()
            .setInvoicePrice(product_info["NOTA"]["Valor"])
            .build()
        )
    