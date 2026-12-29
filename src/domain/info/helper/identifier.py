import copy

def getIdentifierData (product_data, boxCode):
    identifier = {
        "boxCode": boxCode,
        "productName": product_data["infoName"]
    }
    return identifier

def injectIdentifier (object, identifier):
    newObject = copy.deepcopy(object)

    for key in identifier:
        newObject[key] = identifier[key]

    return newObject
