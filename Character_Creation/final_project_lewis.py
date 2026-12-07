import json
from util.file_write import file_write
from util.fetch import fetch

url = "https://api.open5e.com/v2/"
# url = "https://api-beta.open5e.com/v2/"
# url = "https://api.open5e.com/v1/"
# ARMOR_URL = ""


def jprint(obj):
    text = json.dumps(obj, sort_keys=True, indent=4)
    print(text)


def clean_name(name):
    return name.replace("_", " ")


def title(str="Menu"):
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


def print_menu_choices(menu):
    sorted_keys_list = sorted(menu.keys())
    title()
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
        choice = input("do we want to write this?")

        if choice == "yes":
            try:
                file_write(resp)
                print("write successful")
            except Exception as e:
                print(e)
                print("failed at if statement")

        # type in to next options
        choice = input("continue onto the\nnext page: 'yes'\nprevious page: 'back'\nquit: 'q'\n")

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
            # choose url to make next step in navigation
            url = print_menu_choices(resp)
            print("success on aquiring url")
