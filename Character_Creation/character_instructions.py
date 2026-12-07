import json
from CharacterCreation import Character
from util.fetch import fetch
from util.file_write import file_write
from steps.step_1 import get_class_information
# import os 
# from dotenv import load_dotenv
# load_dotenv()
# rulesets_url = os.getenv('rulesets_url')

rulesets_url = 'https://api-beta.open5e.com/v2/rulesets/'

def create_character():
    created_character = Character()

    resp = fetch(rulesets_url)
    cc_init_instructions = resp['results'][1]
    print(cc_init_instructions['desc'])

    character_creation_walkthrough =  cc_init_instructions['rules']

    user_input = input("Do you wish to continue?\n")

    for step in character_creation_walkthrough:
        # use step['index] to see what step we are on
        process = f"{step['name'].upper()}\n{step['desc']}"
        print(f"\n{process}")

        if step['index']==1:
            print("Refer to the list above")
            user_input = input("Which class would you like to be?\n")
            class_choice = get_class_information(user_input)
            created_character.step1_character_class(user_input, class_choice)


        created_character.print_character()
        user_input = input("continue or quit?")

    print("exited")


    # test print as i move forward
    # print(cc_instructions['desc'])

create_character()