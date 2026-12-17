import json

def save_products(products, filename):
    with open(filename, "w") as json_file:
        json.dump(products, json_file, indent=2)

def add_product(products, filename):
    print("\n------Add a new product------")

    name = input("Name: ")
    material = input("Material: ")
    product_type = input("Type: ")
    price_text = input("Price: ")
    description = input("Description: ")

    # Checing if all the fields are fill
    if name == "" or material == "" or product_type == "" or price_text == "" or description == "":
        print("All files are required.")
        return

    # Making sure user put number and not string
    try:
        price = float(price_text)
    except ValueError:
        print("Price must be a number.")
        return

    for product in products:
        if product["name"].lower() == name.lower():
            print("A product with that name already exist.")
            return


    new_product = {
        "name" : name,
        "material" : material,
        "type" : product_type,
        "price" : price,
        "description" : description
    }

    products.append(new_product)
    save_products(products, filename)
    print(f"\n-----{name} added successfully to the products list.-----")