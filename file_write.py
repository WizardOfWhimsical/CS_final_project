import json
from pathlib import Path

file_path = Path(__file__).parent / "nav_file.json"
def file_write(item):
    try:
      with open(file_path, "r+") as file:
        current_data = json.load(file)

        for item in current_data:
          if item["id"] == item["id"]:
            raise ValueError("Items exists already")

        current_data.append(item)
        file.seek(0)
        file.truncate()
        json.dump(current_data, file, indent=4)
        file.close()
    except Exception as e:
      print(e)
      print("^^^^This went wrong with the save")
      raise