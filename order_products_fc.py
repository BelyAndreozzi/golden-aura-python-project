
# def order_products():
#     print("Mubarak working here")


def order_products(products, order):

    if not products:
        print("No products available.")
        return order

    while True:

        print("\n--- Order Products ---")

        # Display available products
        i = 0

        while i < len(products):
            print(f"{i + 1}. {products[i]['name']}")
            i += 1

        print("0. Back to main menu")

        try:
            product_number = int(input(
                "\nSelect a product to order: "
            ))

            if product_number == 0:
                return order

            if product_number < 1 or product_number > len(products):
                print("Invalid product number.")
                continue

            # Ask customer for quantity
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

            # Get selected product
            selected_product = products[product_number - 1]

            # Add product to existing order
            order.append({
                "name": selected_product["name"],
                "price": selected_product["price"],
                "quantity": quantity
            })

            print("\nProduct added successfully!")
            print(f"{quantity} x {selected_product['name']} added to your order.")

            # Customer continuation options
            while True:

                print("\n1. Continue adding products")
                print("2. Back to main menu")

                choice = input("\nChoose an option: ").strip()

                if choice == "1":
                    break

                elif choice == "2":
                    return order

                else:
                    print("Invalid option. Please enter 1 or 2.")

        except ValueError:
            print("Please enter a valid number.")


# Run ordering function independently
if __name__ == "__main__":
    import json

    with open("items.json", "r") as f:
        products = json.load(f)

    order = []

    order_products(products, order)