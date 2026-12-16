# def display_product():
#     print("Sushma is working here")


# ----------------------------------------------------------
# The Jewelry - Simple Order Application
# ----------------------------------------------------------
# This program currently allows customers to:
#   1. View the list of products (loaded from items.json)
# ----------------------------------------------------------

import json
from pathlib import Path

ITEMS_FILE = "D:\Python-work\Golden-aura\golden-aura-python-project\items.json"


def load_products(filename=ITEMS_FILE):
    """Load the product list from a JSON file."""
    try:
        with open(filename, "r") as f:
            return json.load(f)

    except FileNotFoundError:
        print(f"Error: could not find {filename}")

    except json.JSONDecodeError:
        print(f"Error: {filename} is not valid JSON")

    return []


def view_products(products):
    """Display a numbered list of products."""

    print("\n--- Products ---")

    if not products:
        print("No products available.")
        return

    i = 0

    while i < len(products):
        print(f"{i + 1}. {products[i]['name']}")
        i += 1


def show_menu():
    print("\nWelcome to Golden Aura! Check out our products:")
    print("1. View products")
    print("2. View product details")
    print("3. Add product to order")
    print("4. Review order")
    print("5. Apply staff discount")
    print("6. Save order to TXT")
    print("7. Exit")


def main():
    products = load_products()

    while True:
        show_menu()

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            view_products(products)

        elif choice in ("2", "3", "4", "5", "6"):
            print("\nThis feature is coming soon.")

        elif choice == "7":
            print("\nThanks for visiting. Goodbye!")
            break

        else:
            print("\nInvalid option, please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
    