import json

filename = 'items.json'

with open(filename, "r") as json_file:
    products_data = json.load(json_file)

#print(products_data)