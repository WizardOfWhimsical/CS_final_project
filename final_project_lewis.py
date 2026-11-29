import json
import requests
from file_write import file_write

url = "https://api.open5e.com/v2/"
# ARMOR_URL = ""


def jprint(obj):
    text = json.dumps(obj, sort_keys=True, indent=4)
    print(text)


def clean_name(name):
    return name.replace("_", " ")


def title(str):
    print("****************")
    print(f"{str}")
    print("****************")


# shows key/values in alphabetic digestible information
def print_information(item):
    sorted_item = sorted(item.keys())
    title(item["name"])
    for key in sorted_item:
        if key != "document":
            print(f"{clean_name(key)}:\n\t {item[key]}")


# prints whole object
def show_object(obj):
    for item in obj:
        print(item)


# shows single key of nested dict in a list
def show_list_objects(obj, key):
    for item in obj:
        print(item[key])


def fetch(url):
    print("fetching info....")
    response = requests.get(url)

    if response.status_code != 200:
        print("something went wrong in fetch")

    print("successfully recieved.")
    dicts_list = response.json()

    return dicts_list


def print_menu_choices(menu):
    sorted_keys_list = sorted(menu.keys())
    title("MENU CHOICES")
    show_object(sorted_keys_list)
    print()
    choice = input("Please pick an Option on the menu as you see it\n")
    return menu[choice]



if __name__ == "__main__":
    choice = ""
    while choice != "q":
        resp = fetch(url)
        jprint(resp)
        choice = input()

        if choice == "yes":
            try:
                file_write(resp)
                print("write successful")
            except Exception as e:
                print(e)
                print("failed at if statement")

        url = print_menu_choices(resp)
        print("success on aquiring url")
        choice = input("continue?")
# response = requests.get("http://api.open-notify.org/astros.json")
# print(menu)
# for person in list_people["people"]:
#     print(f"{person['name']} in on {person['craft']} in space-station")
# print(json.dumps(response.json(),indent=4))
