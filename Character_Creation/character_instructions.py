import json
from util.fetch import fetch
from util.file_write import file_write
# import os 
# from dotenv import load_dotenv
# load_dotenv()
# rulesets_url = os.getenv('rulesets_url')

rulesets_url = 'https://api-beta.open5e.com/v2/rulesets/'

resp = fetch(rulesets_url)
