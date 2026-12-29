from .box_enum import BoxStatus

class ProductBox:
    def __init__ (self):
        self.boxCode     = None
        self.boxStatus   = BoxStatus.AWAITING_BOXING

class ProductBoxBuild:
    def __init__ (self):
        self._productBox = ProductBox()

    def setBoxCode (self, box_code):
        self._productBox.boxCode   = box_code
        self._productBox.boxStatus = BoxStatus.COMPLETED
        return self

    def updateStatus (self, box_status):
        self._productBox.boxStatus = box_status
        return self

    def updateStatusDescription (self):
        self._productBox.boxStatus = self._productBox.boxStatus.value
        return self

    def build (self):
        self.updateStatus(self._productBox.boxStatus)
        self.validate()
        self.updateStatusDescription()

        return self._productBox.__dict__

    def validate (self):
        if self._productBox.boxStatus == BoxStatus.AWAITING_BOXING:
            return
        elif self._productBox.boxStatus == BoxStatus.COMPLETED:
            self.validateNonEmptyValues(["boxCode"])
        else:
            raise ValueError("Invalid 'ProductBox' status error: " + self._productBox.boxStatus)

    def validateNonEmptyValues (self, nameProperties):
        for nameProperty in nameProperties:
            propertyValue = getattr(self._productBox, nameProperty)
            if not propertyValue:
                raise ValueError("The property '" + nameProperty + "' cannot be an empty value on the class 'ProductBox'")
