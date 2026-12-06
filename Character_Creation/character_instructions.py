import json
from util.fetch import fetch
from util.file_write import file_write
# import os 
# from dotenv import load_dotenv
# load_dotenv()
# rulesets_url = os.getenv('rulesets_url')

rulesets_url = 'https://api-beta.open5e.com/v2/rulesets/'

def create_character():

    resp = fetch(rulesets_url)
    cc_init_instructions = resp['results'][1]
    print(cc_init_instructions['desc'])

    character_creation_walkthrough =  cc_init_instructions['rules']

    user_input = input("Do you wish to continue?\n")

    for step in character_creation_walkthrough:
        
        if user_input == 'q':
            break

        process = f"{step['name'].upper()}\n{step['desc']}"
        print(f"\n{process}")

        user_input = input("continue or quit?")

    print("exited")


    # test print as i move forward
    # print(cc_instructions['desc'])

create_character()