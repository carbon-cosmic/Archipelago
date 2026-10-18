from typing import Optional
from worlds.AutoWorld import World
from ..Helpers import clamp, get_items_with_value
from BaseClasses import MultiWorld, CollectionState

import re

# Sometimes you have a requirement that is just too messy or repetitive to write out with boolean logic.
# Define a function here, and you can use it in a requires string with {function_name()}.

# You can also pass an argument to your function, like {function_name(15)}
# Note that all arguments are strings, so you'll need to convert them to ints if you want to do math.

# You can also return a string from your function, and it will be evaluated as a requires string.

def can_access_comet(world: World, type: int, galaxy: str):
    comet_list = {
        0: "Speedy",
        1: "Daredevil",
        2: "Cosmic",
        3: "Fast-Foe",
        4: "Purple"
    }
    if world.options.comet_medal_items == 0:
        return f"|Has {comet_list[type]} Comets|"
    else:
        return f"{{|Has {comet_list[type]} Comets| and |{galaxy} Comet Medal|)}}"
def medium_logic():
    return "{YamlCompare(logic_difficulty >= 1)}"
def hard_logic():
    return "{YamlCompare(logic_difficulty == 2)}"
def needs_purple_coins(world: World, galaxy:str):
    return f"{{ItemValue({galaxy} PC:{world.options.purple_coin_count})}}"
