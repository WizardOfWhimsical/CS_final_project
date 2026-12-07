import json
from util.fetch import fetch
from util.file_write import file_write

def background_url(job):
    return f"https://api.open5e.com/v2/backgrounds/?name__icontains={job}"

url = "https://api-beta.open5e.com/v2/backgrounds/"

def choose_background():
    try:
        resp = fetch(url)

    except Exception as e:
        print(e)
        print("^^Choose Background")

    for bg_option in resp['results']:
        print(bg_option['key'])

    user_input = input('Pick you background job\n')
    return user_input

def get_background(job):
    bg_pro = []
    try:
        bg_choice = fetch(background_url(job))

    except Exception as e:
        print(e)
        print("^^Get Background")

    for pro in bg_choice['results']:
        assign_bg = {
            'name':pro['name']
            'description':pro['desc']
            'type': pro['type']
        }
        bg_pro.append(assign_bg)
    return bg_pro






get_background(choose_background())
