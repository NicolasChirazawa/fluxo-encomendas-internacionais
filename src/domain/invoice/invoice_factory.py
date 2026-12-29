from .invoice_class import ProductInvoiceBuild
from src.infra.helper.search_value_dict import search_value_dict_valid

class InvoiceDataFactory:
    def create(self, product_info):

        key = ["PURCHASE", "payment_date"]
        has_purchase_date = search_value_dict_valid(product_info, key)

        if not has_purchase_date:
            return (
                ProductInvoiceBuild()
                .build()
            )

        key = ["INVOICE"]
        has_invoice = search_value_dict_valid(product_info, key)

        if not has_invoice:
            return (
                ProductInvoiceBuild()
                .setPurchaseInvoicePrice(product_info["PURCHASE"]["PAYMENT"]["price"], product_info["PURCHASE"]["PAYMENT"]["tax"])
                .build()
            )

        return (
            ProductInvoiceBuild()
            .setInvoicePrice(product_info["INVOICE"]["price"])
            .build()
        )
    