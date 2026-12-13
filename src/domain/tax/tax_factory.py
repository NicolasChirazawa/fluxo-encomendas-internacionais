from .tax_class import ProductTaxBuild
from src.infra.helper.search_value_dict import search_value_dict_valid

class ProductTaxFactory:
    def create(self, box_info, product_code, product_list):

        key = ["IMPOSTO"]
        has_tax = search_value_dict_valid(box_info, key)

        if not has_tax:
            return (
                ProductTaxBuild()
                .build()
            )

        keys = ["IMPOSTO", "Data_do_Imposto"]
        has_date_tax = search_value_dict_valid(box_info, keys)

        if not has_date_tax:
            return (
                ProductTaxBuild()
                .setDateLimit(box_info["IMPOSTO"]["Data_Limite_Pagamento"])
                .build()
            )

        return (
                ProductTaxBuild()
                .setDateLimit(box_info["IMPOSTO"]["Data_Limite_Pagamento"])
                .setTaxDate(box_info["IMPOSTO"]["Data_do_Imposto"])
                .setTaxPrice(box_info, product_code, product_list)
                .build()
            )
