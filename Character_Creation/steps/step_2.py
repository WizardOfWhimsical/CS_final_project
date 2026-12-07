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

def get_background(job):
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

def language_url(language):
    return f"https://api-beta.open5e.com/v2/languages/?name__iexact={language}"

language_choices = 'https://api.open5e.com/v2/languages/'

def choose_languages():
    try:
        resp = fetch(language_choices)
    except Exception as e:
        print(e)
        print("^^getting languages failed")
    
    for language in resp['results']:
        print(language['name'])

    user_input = input("enter all languages that you, seperating them with a space\n")
    return user_input

def get_languages(list_url):
    choosen_languages = []
    for url in list_url:
        try:
            resp = fetch(language_url(url))
        except Exception as e:
            print(e)
            print("^^getting language failed")

        to_set = resp['results'][0]

        language = {
            'name':to_set['name'],
            'description':to_set['desc'],
            'is_exotic':to_set['is_exotic'],
            'is_secret':to_set['is_secret'],
            'script_language':to_set['script_language']
        }
        choosen_languages.append(language)

    print(json.dumps(choosen_languages,indent=4))
    return choosen_languages

def background_story(story):
    user_input=input("Tell the history of your life?")
    return user_input