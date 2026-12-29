import copy

def getIdentifierData (product_data):
    identifier = {
        "productName": product_data["name"]
    }
    return identifier

def injectIdentifier (object, identifier):
    newObject = copy.deepcopy(object)

    for key in identifier:
        newObject[key] = identifier[key]

    return newObject
