from . import state
from . import spells
import random as r
def goblin_attack():
    damage = r.randint(0,30)
    state.player_hp = state.player_hp - damage
    print(f"The goblin dealt {damage} damage!")