from domain.delivery.delivery_class import ProductDeliveryBuild
from src.infra.helper.search_value_dict import search_value_dict_valid


class ProductDeliveryFactory:
    def create(self, box_info):

        key = ["ENTREGA"]
        has_arrive = search_value_dict_valid(box_info, key)

        if not has_arrive:
            return (
                ProductDeliveryBuild()
                .build()
            )

        keys = ["ENTREGA", "Data_da_Entrega"]
        has_date_arrive = search_value_dict_valid(box_info, keys)

        if not has_date_arrive:
            return (
                ProductDeliveryBuild()
                .setDeliveryRegister()
                .build()
            )

        return (
            ProductDeliveryBuild()
            .setDeliveryDate(box_info["ENTREGA"]["Data_da_Entrega"])
            .build()
        )
