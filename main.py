import json
from order_review_fc import order_review
from order_products_fc import order_products
from display_product_fc import view_products
from menu_employees import employee_menu
from checkout_fc import checkout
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

def load_members(filename):
        try:
            with open (filename, "r") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return[]

def show_menu():
    print("\n -- Menu --")
    print("1. View products")
    print("2. Add product to order")
    print("3. Review order")
    print("4. Checkout")
    print("5. Exit")
    print("6. Employee menu")
    print("7. Sign up to blue sky")
    


def main():
    products = load_products(filename)
    members = load_members(members_file)
        
    #dummy list
    order = []

    while True:
        show_menu()

        print("\nType '4' or 'exit' if you want to leave us")
        choice = input("Or type a number to check out our options: ").strip()

        if choice == "1":
            view_products(products)

        elif choice == "2":
            order = order_products(products, order)

        elif choice == "3":
            if not order:
                print("\nAdd some products before reviewing!")
            else:
                order_review(order, products)

        elif choice == "4":
            checkout()

        elif choice == "5" or choice.lower() == "exit":
            print("\nThanks for visiting. Goodbye!")
            break
        elif choice.lower() == "employee menu" or choice == "6":
            password = input("Insert top secret password: ")
            if password == "employee":
                employee_menu(products, filename)
                
            else:
                print("Thats not the correct password")
        elif choice == "7":
            bluesky_member(members, members_file)

        else:
            print("\nInvalid option, please enter a number from 1 to 5.")


print("\n==================== Golden Aura CLI ====================")
print("\nWelcome to Golden Aura!")
main()