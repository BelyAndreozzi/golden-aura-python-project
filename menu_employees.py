from add_product_fc import add_product
from update_stock_fc import update_stock
from view_bluesky_records_fc import show_bluesky_members


def show_employee_menu():
    print("\n -- Menu --")
    print("1. Add new product")
    print("2. Edit a product")
    print("3. View blue sky members records")
    print("3. Main menu")


def employee_menu(products, filename):
    print("=" *66)
    print("\n\nWelcome to the employee menu")

    while True:
        show_employee_menu()

        print("\nType '3' or 'exit' to finish your process")
        choice = input("Or type a number to pick one of our options: ").strip()

        if choice == "1":
            add_product(products, filename)

        elif choice == "2":
            update_stock(filename)

        elif choice == "3":
            view_bluesky_records()


        elif choice == "4" or choice.lower() == "main menu":
            print("Going back to main menu.")
            break
                    
        else:
            print("\nInvalid option, please enter a number from 1 to 5.")