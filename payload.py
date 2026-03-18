from util.configurations import getQuery


def addBookPayload(isbn):
    body = {

        "name": "Learn Appium Automation with Java",
        "isbn": isbn,
        "aisle": "227",
        "author": "John foe"
    }
    return body

def buildPayloadFromDB(query):
    addBody = {}
    tp = getQuery(query)
    addBody["name"] = tp[0]
    addBody["isbn"] = tp[1]
    addBody["aisle"] = tp[2]
    addBody["author"] = tp[3]
    return addBody