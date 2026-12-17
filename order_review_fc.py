strikethrough = "\033[9m"
reset = "\033[0m"
def order_review(order, products):
    total = 0

    print("=" * 66)
    print("\n Let's review your order! \n")
    print(f"{'PRODUCT':<28} {'QTY':>4} {'EACH':>10} {'SUBTOTAL':>12}")
    print("-" * 66)

    for item in order:
        item_name = item[0]
        quantity = item[1]

        for product in products:
            if product["name"] == item_name:
                price = product["price"]
                line_total = price * quantity
                total = total + line_total

                print(f"{product['name']:<28} x{quantity} {'€':>9}{price} {'€':>11}{line_total}")
                print("-" * 66)
    print(f"{'TOTAL':<54} {'€':>10}{total} \n")
    print("=" * 66 )

    decided = False
    while not decided:
        choice = input("Would you like to apply an employee discount? YES or NO: ").strip().lower()
        if choice == "yes":
            decided = True
            password = input("Insert employee password to apply discounts: ")
            if password == "employee":
                print("\nThe employee discount is 20%\n")
                discount = 0.80
                total = 0
                print(f"{'PRODUCT':<28} {'QTY':>4} {'EACH':>10} {'SUBTOTAL':>12}")
                print("-" * 66)
                for item in order:
                        item_name = item[0]
                        quantity = item[1]

                        for product in products:
                            if product["name"] == item_name:
                                price = product["price"]
                                line_total = price * quantity * discount
                                total = total + line_total
                
                                print(f"{product['name']:<28} x{quantity} {"€":>9}{price} {"€":>11}{line_total}")
                                print("-" * 66)
                print(f"{'TOTAL':<46} WAS {strikethrough}€{total/discount}{reset}")
                discount_label = f"{(1 - discount) * 100:.0f}% discount --->"
                print(f"{discount_label:>40}{'NOW':>10} €{total:.2f} \n")
                print("=" * 66 )
                print("Thank you for shopping with us!")
            else:
                print(f"Wrong password. Your total remains €{total}. Thank you for shopping with us!")
        elif choice == "no":
            decided = True
            print(f"\nYour total remains €{total}. Thank you for shopping with us!")
        else:
            print("Incorrect input.")


    
    print("\n")
        