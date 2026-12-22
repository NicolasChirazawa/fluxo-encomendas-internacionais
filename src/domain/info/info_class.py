class ProductInfo:
    def __init__(self):
        self.infoName  = None
        self.infoLink  = None
        self.infoBrand = None
        self.infoLine  = None
        self.infoScale = None

class ProductInfoBuild:
    def __init__(self):
        self._productInfo = ProductInfo()

    def setInfoName(self, info_name):        
        self._productInfo.infoName = info_name
        return self

    def setInfoLink(self, info_link):
        self._productInfo.infoLink = info_link
        return self

    def setInfoBrand(self, info_brand):
        self._productInfo.infoBrand = info_brand
        return self

    def setInfoLine(self, info_line):
        self._productInfo.infoLine = info_line
        return self

    def setInfoScale(self, info_scale):
        self._productInfo.infoScale = info_scale
        return self

    def build(self):
        self.validate()
        return self._productInfo.__dict__

    def validate(self):
        self.validateNonEmptyValues(["infoName", "infoLink"                                      ])
        self.validateStrValues     (["infoName", "infoLink", "infoBrand", "infoLine", "infoScale"])
        self.validateLink          ("infoLink"                                                    )

    def validateNonEmptyValues (self, nameProperties):

        for nameProperty in nameProperties:
            propertyValue = getattr(self._productInfo, nameProperty)
            if not propertyValue:
                raise ValueError("The property '" + nameProperty + "' cannot be an empty value on the class 'ProductInfo'")

    def validateStrValues (self, nameProperties):

        for nameProperty in nameProperties:
            propertyValue = getattr(self._productInfo, nameProperty)
            
            if propertyValue and type(propertyValue) != str:
                raise ValueError("The property '" + nameProperty + "' needs to be an str value, the value is: " + self._productInfo[nameProperty])

    def validateLink (self, link):

        propertyValue = getattr(self._productInfo, link)

        non_find     = -1
        
        pre_links    = ["http://", "https://"]
        has_pre_link = False

        for pre_link in pre_links:
            if propertyValue.find(pre_link) != non_find:
                has_pre_link = True

        if has_pre_link == False:
            raise ValueError("Link is invalid because there is not 'pre-link' ('http//' or 'https//') on the link " + propertyValue)


        has_pos_link = False
        pos_links     = [".com", ".net"]
        
        for pos_link in pos_links:
            if propertyValue.find(pos_link) != non_find:
                has_pos_link = True

        if has_pos_link == False:
            raise ValueError("Link is invalid because there is not 'pos-link' ('.com' or '.net') on the link " + propertyValue)