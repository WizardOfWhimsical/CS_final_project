import requests
import json

def fetch(url):

    try:
        print("fetching info....")
        response = requests.get(url, headers={"Accept": "application/json"})

        if response.status_code != 200:
            print("response failed")
            raise ValueError("fetch failed")
        
        dicts_list = response.json()
        print("successfully recieved.")

        return dicts_list
    except Exception as e:
        print(e)
        print("^^^This happened")
        raise
