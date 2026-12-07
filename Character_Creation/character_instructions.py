import json
from CharacterCreation import Character
from util.fetch import fetch
from util.file_write import file_write
from steps.step_1 import get_class_information
import steps.step_2 as *


rulesets_url = 'https://api-beta.open5e.com/v2/rulesets/'

def create_character():
    created_character = Character()

    resp = fetch(rulesets_url)
    cc_init_instructions = resp['results'][1]
    print(cc_init_instructions['desc'])

    character_creation_walkthrough =  cc_init_instructions['rules']

    for step in character_creation_walkthrough:
        
        process = f"{step['name'].upper()}\n{step['desc']}"
        print(f"\n{process}")
        user_input = input("continue or quit?")

        if user_input == 'q':
            break
        elif step['index']==1:
            print("Refer to the list above")
            user_input = input("Which class would you like to be?\n")
            class_choice = get_class_information(user_input)
            created_character.step1_character_class(user_input, class_choice)
            file_write(created_character)
        elif step['index']==2:
            background = get_background(choose_background())
            species = get_species(choose_species())
            languages = get_languages(choose_languages())
            created_character.step2_origin(species,background,languages)
            created_character.set_species(species)
            file_write(created_character)
        elif step['index']==3:
            created_character.step3_ability_score()
            file_write(created_character)
        else:
            created_character.print_character()

    # file_write(created_character)
    print("exited")


    # test print as i move forward
    # print(cc_instructions['desc'])

create_character()