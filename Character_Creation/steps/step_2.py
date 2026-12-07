import json
from util.fetch import fetch
from util.file_write import file_write

def background_url(job):
    return f"https://api.open5e.com/v2/backgrounds/?name__icontains={job}"

background_choices = "https://api-beta.open5e.com/v2/backgrounds/"

def choose_background():
    try:
        resp = fetch(background_choices)

    except Exception as e:
        print(e)
        print("^^Choose Background")

    for bg_option in resp['results']:
        print(bg_option['name'])

    user_input = input('Pick you background job\n')
    return user_input

def get_background_proficiencies(job):
    bg_pro = []
    try:
        bg_choice = fetch(background_url(job))

    except Exception as e:
        print(e)
        print("^^Get Background")

    benefits = bg_choice['results'][0]['benefits']
    # print(json.dumps(benefits,indent=4))

    for pro in benefits:
        # print(json.dumps(pro,indent=4))
        assign_bg = {
            'name':pro['name'],
            'description':pro['desc'],
            'type': pro['type']
        }
        bg_pro.append(assign_bg)
    return bg_pro


def species_url(species):
    return f"https://api-beta.open5e.com/v2/species/?name__icontains={species}"

species_choices = "https://api-beta.open5e.com/v2/species/"

def choose_species():
    try:
        resp = fetch(species_choices)

    except Exception as e:
        print(e)
        print("^^Get Species")
    print(json.dumps(resp,indent=4))
    for species_option in resp['results']:
        print(species_option['name'])

    user_input = input('Pick you species\n')
    return user_input


def get_species(spec):
    spec_pro = []
   
    try:
        spec_choice = fetch(species_url(spec))

    except Exception as e:
        print(e)
        print("^^Get species")
        raise

    traits = spec_choice['results'][0]['traits']

    for pro in traits:

        assign_trait = {
            'name':pro['name'],
            'description':pro['desc'],
            'type': pro['type'],
            'order': pro['order']
        }
        spec_pro.append(assign_trait)
    print(json.dumps(spec_pro,indent=4))
    return spec_pro

language_url = 'https://api.open5e.com/v2/languages/'
def choose_languages():
    try:
        resp = fetch(language_url)
    except Exception as e:
        print(e)
        print("^^getting languages failed")
    
    for language in resp['results']
        print(language['name'])

    user_input = input("enter all languages that you, seperating them with a space\n")
    return user_input
