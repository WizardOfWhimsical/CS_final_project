import json
import math
import random
import string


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

    # stats_to_assign = dialog["stats_to_assign"]
    stat_set_values = {}
    stat_list = stat_rolls()
    option_value = how_many_letters(6)

    print("stat_assignment_explaination")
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
    def __init__(self):
        self.species = ""
        self.character_class = ""
        self.xp = 0
        self.level = 1
        self.proficiencies=[]
        self.ability_points = []
        self.equipment = []

    def set_xp(self,xp):
        self.xp = xp
    def add_level(self):
        self.level += 1

    def set_species(self, species):
        self.species = species

    def set_character_class(self,character_class):
        self.character_class = character_class

    def set_proficiency(self,proficiency):
        self.proficiencies = proficiency

    def set_ability_point(self,ability):
        self.ability_points.append(ability)

    def step1_character_class(self, character_class, proficiencies):
        class_pro = {'class_proficiencies':proficiencies}
        self.proficiencies.append(class_pro)
        self.character_class = character_class

    def step2_origin(self,species,background,languages):
        background_proficiencies = {"background_proficiencies":{"species":species,"background_job":background,"languages":languages}}
        self.proficiencies.append(background_proficiencies)
    
    def step3_ability_score(self):
        self.ability.append(set_stats())

    # def step4_alignment(self):

    def print_character(self):
        print(json.dumps(vars(self),indent=4))



if __name__ == "__main__":
    name = intro()
    new_character = Character(name)
    new_character.choose_stats()
    new_character.choose_job()
    new_character.choose_race()
    print("**************")
    print(print(json.dumps(vars(new_character), indent=4)))
    print("**************")
