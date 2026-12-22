from domain.delivery.delivery_enum import DeliveryStatus

class ProductDelivery:
    def __init__ (self):
        self.deliveryDate = None
        self.deliveryStatus = DeliveryStatus.NO_DATA

class ProductDeliveryBuild:
    def __init__ (self):
        self._productDelivery = ProductDelivery()

    def setDeliveryRegister (self):
        self._productDelivery.deliveryStatus = DeliveryStatus.AWAITING_DELIVERY
        return self
    
    def setDeliveryDate (self, delivery_date):
        self._productDelivery.deliveryDate = delivery_date
        self._productDelivery.deliveryStatus = DeliveryStatus.COMPLETED
        return self

    def updateStatus (self, delivery_status):
        self._productDelivery.deliveryStatus = delivery_status
        return self

    def updateStatusDescription (self):
        self._productDelivery.deliveryStatus = self._productDelivery.deliveryStatus.value
        return self

    def build (self):
        self.updateStatus(self._productDelivery.deliveryStatus)
        self.validate()
        self.updateStatusDescription()

        return self._productDelivery.__dict__

    def validate (self):

        if self._productDelivery.deliveryStatus == DeliveryStatus.NO_DATA:
            return
        
        elif self._productDelivery.deliveryStatus == DeliveryStatus.AWAITING_DELIVERY:
            return
        
        elif self._productDelivery.deliveryStatus == DeliveryStatus.COMPLETED:
            self.validateNonEmptyValues(["deliveryDate"])

        else:
            raise ValueError("Invalid 'ProductDelivery' status error: " + self._productDelivery.deliveryStatus)

    def validateNonEmptyValues (self, nameProperties):
        for nameProperty in nameProperties:
            propertyValue = getattr(self._productDelivery, nameProperty)
            if not propertyValue:
                raise ValueError("The property '" + nameProperty + "' cannot be an empty value on the class 'ProductDelivery'")
