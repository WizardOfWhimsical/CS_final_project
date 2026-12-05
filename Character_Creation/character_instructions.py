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
    cc_instructions = resp['results'][1]
    print(cc_instructions['desc'])

    user_input = input("Do you wish to continue?\n")
    while user_input != 'q':
        user_input = input("quit?")


    # test print as i move forward
    # print(cc_instructions['desc'])

create_character()