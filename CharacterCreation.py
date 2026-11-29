import json
import math
import random
import string

race = {
    "human": {"strength": 2, "dexterity": 1, "constitution": 1},
    "elf": {"dexterity": 2, "intelligence": 1, "charisma": 1},
    "dwarf": {"strength": 1, "constitution": 2, "wisdom": 1},
}

job = {
    "warrior": {"weapons": 1, "armor": 2, "experience proficiency": "10%"},
    "archer": {"bow": 2, "one-handed weapons": 1, "light armor": 1},
    "mage": {"one-handed weapons": 1, "light armor": 1, "spell proficiency": 2},
}

explainations = {
    "explaination": "\nWith your stats you will make decissions and make a roll of the die to see if \nyou have successfully passed the stat check. This is called your 'savings throw', \nit is a statistical process inwhich you check numbers aginst your stat to \nsee the out come of a decission. (for more info type 'more')\n",
    "examples": "\nYour strenght will effect 'savings throws' that check against things like how much \nweight you can carry to how much damage you can do in battle. \nYour intellegence will be used with you abilty to cast spells, \nconstitution is how much life you have and how well you take a hit, \ndexetery is how well you move and hit someone, \nwisdom is how well you learn and percieve things around you, \nand charisma is (believe it or not) how good your character is visually percieved in the game by other players.\n",
    "stat_choice_walkthrough": "\nWe will begin by rolling 4 die, \ntaking that total and putting it into a stat. \nYou will get 1 roll/stat and 1 reroll (use it wisely)",
    "stat_assignment_explaination": "\nWe will now take these values and assign them to each stat. \nCareful once assigned, stats maynot be changed.\nYou will be prompted for a letter then its stat you would like to assign said value.\nAfter each assignment the log with update so that you may see what is left.\n",
}
dialog = {
    "intro": "\nHave you ever wanted to get away. find an escape into another world, one of fantastic adventure and imagination. One that will sweep the sorrows of tommorow. well look no further and dive into the world of adventure with Dungeons and Dragons. Here your mind can wonder and create in a manner you have never thought. So lets start the adventure with creating a a basic character.\n",
    "stat_dialog_explainer": "\nHere we will begin to build you stats that will effect everything for your character. If you would like to know how these stats are used in gameplay, type 'explain'\n.",
    "stats_to_assign": [
        "strength",
        "dexterity",
        "constitution",
        "intelligence",
        "wisdom",
        "charisma",
    ],
}


def stat_explainations():
    user_choice = input(f"{dialog['stat_dialog_explainer']}\n")

    if user_choice == "explain":
        user_choice = input(f"{explainations['explaination']}\n")
        if user_choice == "more":
            print(f"{explainations['examples']}\n")

    return print(explainations["stat_choice_walkthrough"])


def intro():
    print(dialog["intro"])
    return input("So choose a name worthy adventurer\n")


def job_choice():
    user_choice = input("Would you like to be a...\nWarrior\nArcher\nMage\n").lower()
    picked = {"job": user_choice, "proficiencies": job.get(user_choice)}
    return picked


def race_choice():
    user_choice = input("Would you like to be a...\nHuman\nElf\nDwarf\n").lower()
    picked = {"race": user_choice, "stat_bonuses": race.get(user_choice)}
    return picked


def stat_dice_roller():
    total = []
    for i in range(4):
        total.append(random.randint(1, 6))
    total.remove(min(total))
    return sum(total)


def stat_rolls():
    hold_stat = []
    for i in range(6):
        hold_stat.append(stat_dice_roller())
    return hold_stat


def how_many_letters(num):
    return list(string.ascii_uppercase[:num])


def ability_mod(num):
    return math.floor((num - 10) / 2)


def set_stats():

    stats_to_assign = dialog["stats_to_assign"]
    stat_set_values = {}
    stat_list = stat_rolls()
    option_value = how_many_letters(6)

    print(explainations["stat_assignment_explaination"])
    print()
    for i in range(len(stat_list)):
        print(f"{option_value[i]} - {stat_list[i]}")

    print(f"Remember the stats are {', '.join(stats_to_assign)}")
    for i in range(len(stat_list)):
        letter = input("Letter: ").upper()
        set_stat = input("Stat to assign value: ").lower()

        while letter not in option_value or set_stat not in stats_to_assign:
            print("Please only enter values on the screen: ")
            letter = input("Letter: ").upper()
            set_stat = input("Stat to assign value: ").lower()

        stat_number = stat_list[option_value.index(letter)]
        stat_set_values[set_stat] = {set_stat: stat_number}
        stats_to_assign.remove(set_stat)
        stat_list.remove(stat_number)

        print(f"\n{', '.join(stats_to_assign)}")
        for i in range(len(stat_list)):
            print(f"{option_value[i]} - {stat_list[i]}")
        print(stat_set_values)
    return stat_set_values


class Character:
    def __init__(self, name):
        self.name = name
        self.race = None
        self.job = None
        self.stats = {
            # "strength": {"strength": 0},
            # "dexterity": {"dexterity": 0},
            # "constitution": {"constitution": 0},
            # "intelligence": {"intelligence": 0},
            # "charisma": {"charisma": 0},
            # "wisdom": {"wisdom": 0},
        }
        self.proficiencies = {}
        self.equipment = {}

    def choose_job(self):
        completed = job_choice()
        self.job = completed["job"]
        self.proficiencies = completed["proficiencies"]

    def choose_stats(self):
        self.stats = set_stats()

    def choose_race(self):
        set_race = race_choice()
        self.race = set_race["race"]

        for stat in set_race["stat_bonuses"]:
            if stat in self.stats:
                bonus = set_race["stat_bonuses"][stat]
                self.stats[stat][stat] += bonus
                self.stats[stat]["ability_modifier"] = ability_mod(
                    self.stats[stat][stat]
                )
                # this erros because of pythons type infrence of the dict
                self.stats[stat]["race_bonus"] = (
                    f"{self.race} {stat}+{set_race['stat_bonuses'][stat]}"  # type: ignore
                )


if __name__ == "__main__":
    name = intro()
    new_character = Character(name)
    new_character.choose_stats()
    new_character.choose_job()
    new_character.choose_race()
    print("**************")
    print(print(json.dumps(vars(new_character), indent=4)))
    print("**************")
