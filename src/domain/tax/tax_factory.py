from .tax_class import ProductTaxBuild
from src.infra.helper.search_value_dict import search_value_dict_valid

class ProductTaxFactory:
    def create(self, box_info, product_code, product_list):

        key = ["TAX"]
        has_tax = search_value_dict_valid(box_info, key)

        if not has_tax:
            return (
                ProductTaxBuild()
                .build()
            )

        keys = ["TAX", "tax_date"]
        has_date_tax = search_value_dict_valid(box_info, keys)

        if not has_date_tax:
            TAX_CURRENCY   = search_value_dict_valid(box_info, ["TAX", "currency"]          )
            DATE_LIMIT     = search_value_dict_valid(box_info, ["TAX", "limit_payment_date"])
            
            return (
                ProductTaxBuild()
                .setTaxCurrency (TAX_CURRENCY                        )
                .setTaxDateLimit(DATE_LIMIT                          )
                .setTaxPrice    (box_info, product_code, product_list)
                .build()
            )

        return (
                ProductTaxBuild()
                .setTaxCurrency (box_info["TAX"]["currency"]          )
                .setTaxDateLimit(box_info["TAX"]["limit_payment_date"])
                .setTaxDate     (box_info["TAX"]["tax_date"]          )
                .setTaxPrice    (box_info, product_code, product_list )
                .build()
            )
