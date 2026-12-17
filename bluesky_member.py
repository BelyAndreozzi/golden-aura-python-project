import json

def save_members(members, filename):
    with open(filename, "w") as json_file:
        json.dump(members, json_file, indent=2)

def bluesky_member(members, filename):
    print("\n -----Willcome to Blue Sky, Please signup-----")

    name = input("Name: ")
    password = input("Password: ")

    if name == "" or password == "":
        print("Name and passwrod are required")
        return

    for member in members:
        if member["name"].lower() == name.lower():
            print("That name is already registered")
            return

    members.append({
        "name" : name,
        "password" : password
    })
    save_members(members, filename)
    print(f"\n------ {name} signed up sueccssfully ------")