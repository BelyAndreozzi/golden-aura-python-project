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

    print(f"{'TOTAL':<54} ${total:>10} \n")
    print("=" * 66 )
    print("\n")
        