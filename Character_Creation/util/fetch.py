import requests
import json

def fetch(url):

    try:
        print("fetching info....")
        response = requests.get(url)

        if response.status_code != 200:
            # print(response.status_code)
            # print(response.text[:500])
            print("response failed")
            raise ValueError("fetch failed")

        dicts_list = response.json()
        print("successfully recieved.")
        # maybe format befor printing?
        # print(dicts_list)

        return dicts_list
    except Exception as e:
        print(e)
        print("^^^this happened")
