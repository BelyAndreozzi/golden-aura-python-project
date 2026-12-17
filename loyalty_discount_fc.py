from getpass import getpass


# Blue Sky membership verification
def blue_sky_login(members):

    while True:

        answer = input(
            "\nAre you a Blue Sky member? (yes/no): "
        ).strip().lower()

        if answer in ["no", "n"]:
            return None

        elif answer in ["yes", "y"]:

            name = input("Enter your username: ").strip()
            password = getpass("Enter your password: ")

            for member in members:

                if (
                    member["name"].lower() == name.lower()
                    and member["password"] == password
                ):

                    print(f"\nWelcome back, {member['name']}!")
                    return member

            print("\nIncorrect username or password.")
            print("Please try again.")

        else:
            print("Please enter yes, y, no or n.")


# Loyalty discount calculation
def loyalty_discount(total, completed_purchases, isMember):

    if not isMember:

        print("\nLoyalty rewards are available to Blue Sky members only.")
        print(f"Amount to pay: €{total:.2f}")

        return total

    next_purchase = completed_purchases + 1

    print("\n" + "=" * 66)
    print("GOLDEN AURA JEWELLERY".center(66))
    print("BLUE SKY LOYALTY REWARDS".center(66))
    print("=" * 66)

    if next_purchase % 10 == 0:

        original_total = total
        discount = round(total * 0.10, 2)
        total = round(total - discount, 2)

        print()
        print("Congratulations, Blue Sky Member!".center(66))
        print(f"You have unlocked your {next_purchase}th purchase reward!".center(66))

        print("\n" + "-" * 66)

        print(f"{'Original order total:':<50} €{original_total:>14.2f}")
        print(f"{'Loyalty discount:':<50} {'10%':>15}")
        print(f"{'Your savings:':<50} €{discount:>14.2f}")

        print("-" * 66)

        print(f"{'TOTAL AMOUNT TO PAY:':<50} €{total:>14.2f}")

    else:

        remaining = 10 - (next_purchase % 10)

        print(f"\nPurchase number: {next_purchase}")
        print(f"Purchases until next reward: {remaining}")
        print("\nKeep shopping to unlock your next reward!")

        print("-" * 66)

        print(f"{'TOTAL AMOUNT TO PAY:':<50} €{total:>14.2f}")

    print("\n" + "=" * 66)
    print("Thank you for shopping with Golden Aura.".center(66))
    print("Your loyalty deserves something special.".center(66))
    print("=" * 66)

    return total


# Automatically retrieve purchase history
def apply_loyalty_discount(total, member):

    if member is None:

        return loyalty_discount(total, 0, False)

    completed_purchases = member.get("completed_purchases", 0)

    return loyalty_discount(total, completed_purchases, True)


# Update purchase count after a successful purchase
def update_purchase_count(member):

    if member is not None:

        member["completed_purchases"] = (
            member.get("completed_purchases", 0) + 1
        )

        print("\nBlue Sky purchase history updated successfully.")


# Independent testing
if __name__ == "__main__":

    print("=" * 66)
    print("GOLDEN AURA LOYALTY TEST".center(66))
    print("=" * 66)

    # Temporary customer records for testing
    members = [
        {
            "name": "Mary",
            "password": "1234",
            "address": "Dublin",
            "completed_purchases": 9
        },
        {
            "name": "John",
            "password": "5678",
            "address": "Dublin",
            "completed_purchases": 4
        }
    ]

    while True:

        # Simulated order total
        total = 100.00

        # Verify customer membership
        member = blue_sky_login(members)

        # Automatically calculate loyalty discount
        total = apply_loyalty_discount(total, member)

        # Confirm purchase
        confirm = input(
            "\nConfirm purchase? (yes/no): "
        ).strip().lower()

        if confirm in ["yes", "y"]:

            update_purchase_count(member)

            print("\nPurchase completed successfully!")

            if member is not None:

                print(
                    f"Completed purchases: "
                    f"{member['completed_purchases']}"
                )

        else:

            print("\nPurchase cancelled.")

        again = input(
            "\nWould you like to test another purchase? (yes/no): "
        ).strip().lower()

        if again not in ["yes", "y"]:

            print("\nThank you for testing Golden Aura.")
            break