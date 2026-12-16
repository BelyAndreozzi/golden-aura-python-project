from view_details_fc import view_details

def view_products(products):
    """Display products and allow user to select one."""

    if not products:
        print("No products available.")
        return

    while True:

        print("\n--- Products ---")

        i = 0

        while i < len(products):
            print(f"{i + 1}. {products[i]['name']}")
            i += 1

        print("0. Back to main menu")

        choice = input("\nSelect a product number: ").strip()

        if choice == "0":
            break

        if choice.isdigit():

            product_number = int(choice)

            if 1 <= product_number <= len(products):

                selected_product = products[product_number - 1]

                #Used the view_details function to connect the details to display the products
                view_details(selected_product)

            else:
                print("\nInvalid product number. Try again.")

        else:
            print("\nPlease enter a valid number.")


""" 
if __name__ == "__main__":
    main() """
    