import json
from pathlib import Path

file_path = Path(__file__).parent.parent / "character_save.json"
def file_write(item):
    try:
      with open(file_path, "r+") as file:
        current_data = json.load(file)
        current_data.append(item)
        # wipe file
        file.seek(0)
        file.truncate()
        # formatting to write json
        json.dump(current_data, file, indent=4)
        file.close()
    except Exception as e:
      print(e)
      print("^^^^This went wrong with the save")
      raise