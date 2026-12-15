import json
from order_review_fc import order_review
from view_details_fc import view_details
from order_products_fc import order_products
from display_product_fc import display_product

filename = 'items.json'

with open(filename, "r") as json_file:
    products_data = json.load(json_file)


loop = True
#Menu 
while loop: 
    prompt = "1. Display products \n2. Order products \n3. View details about products \n4. Review order. "
    selection = input(prompt)
    if int(selection) == 1:
        display_product()
    elif int(selection) == 2:
        order_products()
    elif int(selection) == 3: 
        view_details()
    elif int(selection) == 4: 
        order_review()
    else: 
        loop = False

