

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

                print(f"\n{selected_product['name']}")
                print(f"Details: {selected_product.get('details', 'No details available.')}")

            else:
                print("\nInvalid product number. Try again.")

        else:
            print("\nPlease enter a valid number.")


""" 
if __name__ == "__main__":
    main() """
    