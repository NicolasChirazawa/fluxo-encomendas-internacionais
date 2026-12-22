from .info_class import ProductInfoBuild

class InfoDataFactory:
    def create(self, product_info):

        return (
                ProductInfoBuild()
                .setInfoName (product_info["name"] )
                .setInfoLink (product_info["link"] )
                .setInfoBrand(product_info["brand"])
                .setInfoLine (product_info["line"] )
                .setInfoScale(product_info["scale"])
                .build()
            )
