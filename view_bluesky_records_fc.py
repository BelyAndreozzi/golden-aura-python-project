# read bluesky_members.json 
# store the members 
'''
#print every member on that list 
def view_bluesky_records():
    print("The members should be displayed here")
'''

import json
from pathlib import Path


# bluesky_members.json must be in the same folder as this file
members_file = Path(__file__).parent / "bluesky.json"


def load_members():
    """Load the Blue Sky members from the JSON file."""
    try:
        with open(members_file, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print(f"Error: could not find {members_file.name}")

    except json.JSONDecodeError:
        print(f"Error: {members_file.name} is not valid JSON")

    return []


def show_bluesky_members():
    """Display the details of every Blue Sky member."""
    members = load_members()

    if not members:
        print("No Blue Sky members to show.")
        return

    print("\n--- Blue Sky Members ---")

    i = 0

    while i < len(members):
        member = members[i]

        print("=" * 66)
        print(f"Member {i + 1}")
        print(f"Name: {member.get('name', 'Not provided')}")
        print(f"Password: {member.get('password', 'Not provided')}")
        print(f"Address: {member.get('address', 'Not provided')}")
        print(f"Number of purchases: {member.get('number_purchases', 0)}")

        i += 1

    print("=" * 66)


# # Lets you test this file on its own
# if __name__ == "__main__":
#     show_bluesky_members()