
# important variables
player_hp = 100
mana = 100
goblin_hp = 100


def costs(amount):

    
    def decorator(func):
        def wrapper():
                
                global mana
                if amount <= mana:
                     mana = mana - amount
                     func()
                     return True
                else:
                     print("Not enough mana")
                     return False
        return wrapper
    return decorator
        
def show_status():
     print(f"Player HP: {player_hp} | Mana: {mana} | Goblin HP: {goblin_hp}")

