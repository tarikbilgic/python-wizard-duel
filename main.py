from Wizard import state, spells, goblin

while state.player_hp > 0 and state.goblin_hp > 0:

    state.show_status()
    print("")
    if spells.spells() == True:
        
        print("")
        if state.mana < 100:
            state.mana = state.mana + 10
            if state.mana > 100:
                state.mana = 100
        if state.goblin_hp <= 0:
            state.goblin_hp = 0
            print("Well done, you won!!!")
            break

        goblin.goblin_attack()


    if state.player_hp <= 0:
        state.player_hp = 0
        print("Ahh unlucky, the goblin won!")
        break

