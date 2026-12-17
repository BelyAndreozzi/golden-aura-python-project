import json
from order_review_fc import order_review
from order_products_fc import order_products
from display_product_fc import view_products
from bluesky_member import bluesky_member

filename = 'items.json'
members_file = "bluesky.json"

def load_products(filename):
    """Load the product list from a JSON file."""
    try:
        with open(filename, "r") as f:
            return json.load(f)

    except FileNotFoundError:
        print(f"Error: could not find {filename}")

    except json.JSONDecodeError:
        print(f"Error: {filename} is not valid JSON")

    return []

def show_menu():
    print("\n -- Menu --")
    print("1. View products")
    # print("2. View product details") Moved it to display products
    print("3. Add product to order")
    print("4. Review order")
    print("5. Apply staff discount")
    print("6. Exit")


def main():
    products = load_products(filename)
    members = load_members(members_file)
    #dummy list
    order = []

    while True:
        show_menu()

        print("\nType '6' or 'exit' if you want to leave us")
        choice = input("Or type a number to check out our options: ").strip()

        if choice == "1":
            view_products(products)

        elif choice == "2":
            order = order_products(products, order)

        elif choice == "3":
            order_review(order, products)

        elif choice == "4":
            print("apply discount wip")

        elif choice == "5" or choice.lower() == "exit":
            print("\nThanks for visiting. Goodbye!")
            break

        else:
            print("\nInvalid option, please enter a number from 1 to 5.")


print("\n==================== Golden Aura CLI ====================")
print("\nWelcome to Golden Aura!")
main()