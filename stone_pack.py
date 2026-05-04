#### Stone Pack ####

## Head

import random
import time


### Game

player = {"money": 0, "luck": 0, "strength": 0, "power": 0, "rock": "", "combo": False}


def rarity_worth():
    pass


## Pack 1
# Pebble
card1_1 = {"dull_stone", "Common", 10, 0.1, 0}  # Rarity, Power, Worth, In Possession
card1_2 = {"hard_stone", "Common", 10, 0.1, 0}
card1_3 = {"smooth_stone", "Common", 10, 0.1, 0}
card1_4 = {"grainy_stone", "Common", 10, 0.1, 0}
card1_5 = {"cool_stone", "Uncomman", 12, 2.5, 0}
card1_6 = {"big_stone", "Rare", 15, 20, 0}

# Gravel
card1_7 = {"jagged_stone", "Common", 10, 0.1, 0}
card1_8 = {"heavy_stone", "Common", 10, 0.1, 0}
card1_9 = {"porous_stone", "Common", 10, 0.1, 0}
card1_10 = {"rough_stone", "Common", 10, 0.1, 0}
card1_11 = {"warm_stone", "Uncommon", 12, 2.5, 0}
card1_12 = {"great_stone", "Rare", 15, 20, 0}


## Pack 2
# Granite
card2_1 = {
    "weathered_granite",
    "Common",
    20,
    0.2,
    0,
}  # Rarity, Power, Worth, In Possession
card2_2 = {"speckled_granite", "Common", 20, 0.2, 0}
card2_3 = {"dense_granite", "Common", 20, 0.2, 0}
card2_4 = {"polished_granite", "Common", 20, 0.2, 0}
card2_5 = {"clean_granite", "Uncomman", 24, 5, 0}
card2_6 = {"multicolored_granite", "Rare", 30, 40, 0}

# Coal
card2_7 = {"dusted_coal", "Common", 20, 0.2, 0}
card2_8 = {"dark_coal", "Common", 20, 0.2, 0}
card2_9 = {"tinted_coal", "Common", 20, 0.2, 0}
card2_10 = {"pigmented_coal", "Common", 20, 0.2, 0}
card2_11 = {"coal_coal", "Uncommon", 24, 5, 0}
card2_12 = {"shadow_coal", "Rare", 30, 40, 0}


## Pack 3
# Granite
card3_1 = {
    "weathered_granite",
    "Common",
    40,
    0.4,
    0,
}  # Rarity, Power, Worth, In Possession
card3_2 = {"speckled_granite", "Common", 40, 0.4, 0}
card3_3 = {"dense_granite", "Common", 40, 0.4, 0}
card3_4 = {"polished_granite", "Common", 40, 0.4, 0}
card3_5 = {"clean_granite", "Rare", 60, 40, 0}
card3_6 = {"multicolored_granite", "Epic", 100, 100, 0}

# Coal
card3_7 = {"dusted_coal", "Common", 40, 0.4, 0}
card3_8 = {"dark_coal", "Common", 40, 0.4, 0}
card3_9 = {"tinted_coal", "Common", 40, 0.4, 0}
card3_10 = {"pigmented_coal", "Common", 40, 0.4, 0}
card3_11 = {"coal_coal", "Rare", 60, 40, 0}
card3_12 = {"shadow_coal", "Epic", 100, 100, 0}

rock_packs1 = {
    "Pebble": pebble_rock_bottom,
    "Granite": granite_rock_and_roll,
    "C Stone": cornerstone_stoneage,
    "Shooting Star": shooting_star_sky_kick,
    "Ruby": ruby_fire_red,
    "Diamond": diamond_stone_of_light,
}

rock_packs2 = {
    "Gravel": gravel_rocky_start,
    "Coal": coal_dark_awakening,
    "L Stone": limestone_shell_strike,
    "Meteorite": meteorite_ground_punch,
    "Sapphire": sapphire_water_blue,
    "Obsidian": obsidian_stone_of_darkness,
}

binder: {
    "binder1": False,
    "binder2": False,
    "binder3": False,
    "binder4": False,
    "binder5": False,
    "binder6": False,
}

binder1: {
    "card1_1": False,
    "card1_2": False,
    "card1_3": False,
    "card1_4": False,
    "card1_5": False,
    "card1_6": False,
    "card1_7": False,
    "card1_8": False,
    "card1_9": False,
    "card1_10": False,
    "card1_11": False,
    "card1_12": False,
}

pebble_rock_bottom = [
    dull_stone,
    hard_stone,
    smooth_stone,
    grainy_stone,
    cool_stone,
    big_stone,
]
