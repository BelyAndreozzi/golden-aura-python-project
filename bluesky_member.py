import json

def save_members(members, filename):
    with open(filename, "w") as json_file:
        json.dump(members, json_file, indent=2)

def bluesky_member(members, filename):
    print("\n -----Wilcome to Blue Sky, Please signup-----")

    name = input("Name: ")
    password = input("Password: ")
    address = input("Address")

    if name == "" or password == "" or address == "":
        print("Name and passwrod are required")
        return

    for member in members:
        if member["name"].lower() == name.lower():
            print("That name is already registered")
            return

    members.append({
        "name" : name,
        "password" : password,
        "completed_purchases": 0

    })
    save_members(members, filename)
    print(f"\n------ {name} signed up sueccssfully ------")