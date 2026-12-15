import json

filename = 'items.json'

with open(filename, "r") as json_file:
    products_data = json.load(json_file)



def display_product():
    print()
    print(products_data[0])

def order_products():
    print("Mubarak working here")

def view_details():
    print("Masoma working here")

def order_review():
    print("Belen working here")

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

