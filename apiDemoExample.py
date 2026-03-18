import requests

from payload import addBookPayload, buildPayloadFromDB
from util.configurations import getConfig, getConnection
from util.apiResourses import *


url = getConfig()['API']['endpoint'] + ApiResources.addBook
headers ={"Content-Type": "application/json"}
query = 'Select * from books'
addBook_response = requests.post(url, json=buildPayloadFromDB(query),  headers=headers,)
print(addBook_response.text)
response_json = addBook_response.json()
bookId = response_json['ID']
print(bookId)

