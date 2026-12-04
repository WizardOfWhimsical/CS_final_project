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

    try:
        print("fetching info....")
        response = requests.get(url)

        if response.status_code != 200:
            print(response.status_code)
            print(response.text[:500])
            raise ValueError("fetch failed")

        dicts_list = response.json()
        print("successfully recieved.")
        print(dicts_list)

        return dicts_list
    except Exception as e:
        print(e)
        print("^^^this happened")


def print_menu_choices(menu):
    sorted_keys_list = sorted(menu.keys())
    title("MENU CHOICES")
    show_object(sorted_keys_list)
    print()
    choice = input("Please pick an Option on the menu as you see it\n")
    return menu[choice]

history = []

if __name__ == "__main__":
    choice = ""
    while choice != "q":

        # get info -> see info -> do i want to write to file
        resp = fetch(url)
        jprint(resp)
        choice = input("print?")

        if choice == "yes":
            try:
                file_write(resp)
                print("write successful")
            except Exception as e:
                print(e)
                print("failed at if statement")

        choice = input("continue?")

        if choice == 'q':
            break
        elif choice == 'back':
            if len(history) == 0:
                print("This is the first page")
            else:
                url = history.pop()
        else:
            # save url for history traversal
            history.append(url)
            url = print_menu_choices(resp)
            print("success on aquiring url")
