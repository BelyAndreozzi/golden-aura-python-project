import json
from pathlib import Path


# Location of the JSON file
file_path = Path(__file__).parent / "items.json"


# Save updated stock to JSON
def save_stock(products):

    with open(file_path, "w") as file:
        json.dump(products, file, indent=4)


def update_stock(products):

    if not products:
        print("No jewellery products available.")
        return products

    while True:

        print("=" * 66)
        print("\n--- Golden Aura Stock Management ---\n")

        # Display available jewellery products
        i = 0

        while i < len(products):

            print(
                f"{i + 1}. {products[i]['name']} "
                f"- Quantity: {products[i].get('stock', 0)}"
            )

            i += 1

        print("\n0. Back to employee menu")

        try:

            product_number = int(input("\nSelect a jewellery item: "))

            if product_number == 0:
                return products

            if product_number < 1 or product_number > len(products):
                print("Invalid product number.")
                continue

            # Get selected product
            selected_product = products[product_number - 1]

            while True:

                print("=" * 66)
                print("\n--- Stock Options ---\n")

                print(f"Selected product: {selected_product['name']}")
                print(f"Current quantity: {selected_product.get('stock', 0)}")

                print("\n1. View current quantity")
                print("2. Add quantity")
                print("3. Remove quantity")
                print("4. Edit quantity")
                print("5. Back to product selection")

                choice = input("\nChoose an option: ").strip()

                try:

                    # Option 1: View current quantity
                    if choice == "1":

                        print("=" * 66)
                        print("\n--- Current Stock Details ---\n")

                        print(f"Product: {selected_product['name']}")
                        print(f"Material: {selected_product['material']}")
                        print(f"Type: {selected_product['type']}")
                        print(f"Price: €{selected_product['price']:.2f}")
                        print(f"Description: {selected_product['description']}")
                        print(f"Available quantity: {selected_product.get('stock', 0)}")

                        print("=" * 66)

                        input("\nPress Enter to return to stock options...")

                    # Option 2: Add quantity
                    elif choice == "2":

                        old_quantity = selected_product.get("stock", 0)

                        print("\n--- Add Jewellery Stock ---\n")

                        print(f"Product: {selected_product['name']}")
                        print(f"Material: {selected_product['material']}")
                        print(f"Type: {selected_product['type']}")
                        print(f"Current quantity: {old_quantity}")

                        quantity = int(input(
                            f"\nEnter quantity to add to "
                            f"{selected_product['name']}: "
                        ))

                        if quantity <= 0:
                            print("Quantity must be greater than zero.")
                            continue

                        selected_product["stock"] = old_quantity + quantity

                        # Save updated stock
                        save_stock(products)

                        print("=" * 66)
                        print("\n--- Stock Added Successfully ---\n")

                        print(f"Product: {selected_product['name']}")
                        print(f"Previous quantity: {old_quantity}")
                        print(f"Quantity added: {quantity}")
                        print(f"Total available quantity: {selected_product['stock']}")

                        print("=" * 66)

                        input("\nPress Enter to continue...")

                    # Option 3: Remove quantity
                    elif choice == "3":

                        old_quantity = selected_product.get("stock", 0)

                        print("\n--- Remove Jewellery Stock ---\n")

                        print(f"Product: {selected_product['name']}")
                        print(f"Material: {selected_product['material']}")
                        print(f"Type: {selected_product['type']}")
                        print(f"Available quantity: {old_quantity}")

                        if old_quantity == 0:
                            print("\nThere is no stock to remove.")
                            input("\nPress Enter to continue...")
                            continue

                        quantity = int(input(
                            f"\nEnter quantity to remove from "
                            f"{selected_product['name']}: "
                        ))

                        if quantity <= 0:
                            print("Quantity must be greater than zero.")
                            continue

                        if quantity > old_quantity:
                            print("Not enough stock available.")
                            continue

                        # Reason for removing stock
                        print("\n--- Reason for Stock Removal ---")

                        print("1. Damaged jewellery")
                        print("2. Lost or missing jewellery")
                        print("3. Product sold")
                        print("4. Returned to supplier")
                        print("5. Other reason")
                        print("6. Cancel removal")

                        reason_choice = input(
                            "\nSelect a reason: "
                        ).strip()

                        if reason_choice == "1":
                            reason = "Damaged jewellery"

                        elif reason_choice == "2":
                            reason = "Lost or missing jewellery"

                        elif reason_choice == "3":
                            reason = "Product sold"

                        elif reason_choice == "4":
                            reason = "Returned to supplier"

                        elif reason_choice == "5":

                            reason = input(
                                "Enter your reason: "
                            ).strip()

                            if not reason:
                                print("A reason is required.")
                                continue

                        elif reason_choice == "6":
                            print("Stock removal cancelled.")
                            continue

                        else:
                            print("Invalid reason.")
                            continue

                        remaining_quantity = old_quantity - quantity

                        # Confirm before removing stock
                        print("=" * 66)
                        print("\n--- Confirm Stock Removal ---\n")

                        print(f"Product: {selected_product['name']}")
                        print(f"Current quantity: {old_quantity}")
                        print(f"Quantity to remove: {quantity}")
                        print(f"Remaining quantity: {remaining_quantity}")
                        print(f"Reason: {reason}")

                        confirm = input(
                            "\nConfirm removal (yes/no): "
                        ).strip().lower()

                        if confirm != "yes":
                            print("Stock removal cancelled.")
                            continue

                        selected_product["stock"] = remaining_quantity

                        # Save updated stock
                        save_stock(products)

                        print("=" * 66)
                        print("\n--- Stock Removed Successfully ---\n")

                        print(f"Product: {selected_product['name']}")
                        print(f"Previous quantity: {old_quantity}")
                        print(f"Quantity removed: {quantity}")
                        print(f"Remaining quantity: {remaining_quantity}")
                        print(f"Reason: {reason}")

                        print("=" * 66)

                        input("\nPress Enter to continue...")

                    # Option 4: Edit quantity
                    elif choice == "4":

                        old_quantity = selected_product.get("stock", 0)

                        print("\n--- Edit Jewellery Quantity ---\n")

                        print(f"Product: {selected_product['name']}")
                        print(f"Material: {selected_product['material']}")
                        print(f"Type: {selected_product['type']}")
                        print(f"Current quantity: {old_quantity}")

                        new_quantity = int(input(
                            f"\nEnter new quantity for "
                            f"{selected_product['name']}: "
                        ))

                        if new_quantity < 0:
                            print("Quantity cannot be negative.")
                            continue

                        if new_quantity == old_quantity:
                            print("The quantity has not changed.")
                            continue

                        # Reason for editing stock
                        print("\n--- Reason for Editing Quantity ---")

                        print("1. Incorrect stock count")
                        print("2. Employee input mistake")
                        print("3. Physical inventory check")
                        print("4. Other reason")
                        print("5. Cancel editing")

                        reason_choice = input(
                            "\nSelect a reason: "
                        ).strip()

                        if reason_choice == "1":
                            reason = "Incorrect stock count"

                        elif reason_choice == "2":
                            reason = "Employee input mistake"

                        elif reason_choice == "3":
                            reason = "Physical inventory check"

                        elif reason_choice == "4":

                            reason = input(
                                "Enter your reason: "
                            ).strip()

                            if not reason:
                                print("A reason is required.")
                                continue

                        elif reason_choice == "5":
                            print("Stock editing cancelled.")
                            continue

                        else:
                            print("Invalid reason.")
                            continue

                        # Confirm before editing stock
                        print("=" * 66)
                        print("\n--- Confirm Stock Edit ---\n")

                        print(f"Product: {selected_product['name']}")
                        print(f"Previous quantity: {old_quantity}")
                        print(f"New quantity: {new_quantity}")
                        print(f"Reason: {reason}")

                        confirm = input(
                            "\nConfirm changes (yes/no): "
                        ).strip().lower()

                        if confirm != "yes":
                            print("Stock editing cancelled.")
                            continue

                        selected_product["stock"] = new_quantity

                        # Save updated stock
                        save_stock(products)

                        print("=" * 66)
                        print("\n--- Quantity Updated Successfully ---\n")

                        print(f"Product: {selected_product['name']}")
                        print(f"Previous quantity: {old_quantity}")
                        print(f"New quantity: {new_quantity}")
                        print(f"Reason: {reason}")

                        print("=" * 66)

                        input("\nPress Enter to continue...")

                    # Option 5: Back to product selection
                    elif choice == "5":

                        print("\nReturning to product selection...")
                        break

                    else:

                        print("Invalid option. Please enter 1 to 5.")

                except ValueError:

                    print("Please enter a valid whole number.")

        except ValueError:

            print("Please enter a valid product number.")


# Test stock management independently
if __name__ == "__main__":

    with open(file_path, "r") as file:
        products = json.load(file)

    update_stock(products)