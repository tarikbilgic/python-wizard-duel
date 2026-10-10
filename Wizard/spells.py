from . import state
from .state import costs
import random



@costs(45)
def fireball():
    damage = 40
    state.goblin_hp = state.goblin_hp - damage
    print(f"Dealt {damage} damage to the goblin! ")

@costs(15)
def heal():
    amount = 100 - state.player_hp
    if state.player_hp != 100:
        state.player_hp = amount + state.player_hp
        print(f"Added {amount} health, health is now at 100")
    else:
        print("Health is already full")
        state.mana = state.mana + 15


@costs(8)
def zap():
    damage = 6
    state.goblin_hp = state.goblin_hp - damage
    print(f"Dealt {damage} damage to the goblin! ")

spellbook = {
    "fireball": fireball,
    "heal": heal,
    "zap": zap,

}

def spells():
    choice = input(f"What spell do you want? Choices are: {list(spellbook)} ").lower().strip()
    if choice in spellbook:
        true = spellbook[choice]()
        return true

    else:
        print(f"{choice} is not a spell. spells are {list(spellbook)}")
        return False


