import json
from util.fetch import fetch

def class_specific_url(name):
    return f"https://api.open5e.com/v2/classes/?name__iexact={name}"

def get_class_information(choosen_class):
    assigned_proficiencies = []

    try:
        
        resp = fetch(class_specific_url(choosen_class))

        class_result = resp['results'][1] if len(resp['results']) == 0 else resp['results'][0]

        proficiencies = class_result['features']

        sorted_proficiencies = sorted(proficiencies, key=lambda proficiency: proficiency["gained_at"][0]['level'] if proficiency["gained_at"] else 0)


        for prof in sorted_proficiencies:
            assigned_values = {
                'name': prof['name'],
                'description': prof['desc'],
                'gained_at': {'levels': []}
            }

            if len(prof['data_for_class_table']) != 0:
                for info in prof['data_for_class_table']:
                    assigned_values['gained_at']['levels'].append(info)

            assigned_proficiencies.append(assigned_values)

        print(json.dumps(assigned_values, indent=4))
        print("\nit succeeded\n")
        return assigned_proficiencies
    except Exception as e:
        print(e)
        print("\n^^CLASS FETCH FAILED^^\n")
