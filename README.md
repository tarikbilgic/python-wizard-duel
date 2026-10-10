# Wizard Duel ⚔️

A text-based wizard vs goblin game in Python, built to practise decorators, closures, global variables, modules and packages.

You play a wizard in a fight to the death with a goblin. Each turn you pick a spell, spend mana to cast it, and then the goblin hits back for a random amount of damage. Defeat the goblin before it defeats you.

## How to run

You need Python 3 installed. From the folder that contains `main.py` and the `Wizard` folder, run:

```
python main.py
```

Always run `main.py`. The files inside `Wizard/` use package-relative imports, so running them directly will give an import error.

## How to play

Each turn the game shows your status:

```
Player HP: 100 | Mana: 100 | Goblin HP: 100
```

Then type the name of a spell and press Enter.

| Spell | Mana cost | Effect |
|-------|-----------|--------|
| `fireball` | 45 | Deals 40 damage to the goblin |
| `zap` | 8 | Deals 6 damage to the goblin |
| `heal` | 15 | Restores your HP to full (mana is refunded if you're already at full health) |

### Rules

- You start with 100 HP and 100 mana. The goblin starts with 100 HP.
- Every spell costs mana. If you can't afford it, you'll see "Not enough mana" and the goblin does **not** attack.
- Typing something that isn't a spell doesn't use up your turn either.
- After each successful spell you regain 10 mana (capped at 100).
- If your spell kills the goblin, you win before it gets to attack.
- The goblin hits for a random 0 to 30 damage each turn.
- Reach 0 HP and the goblin wins.

## Project structure

```
wizard-duel/
├── main.py            # the game loop
└── Wizard/
    ├── __init__.py    # marks the folder as a package
    ├── state.py       # shared game state and the mana decorator
    ├── spells.py      # the spells, the spellbook and the spell picker
    └── goblin.py      # the goblin's attack
```

## What this project practises

- **Global variables:** `state.py` holds the player HP, goblin HP and mana that every other file reads and changes.
- **Decorators:** `@costs(amount)` is a decorator with an argument. It checks and spends mana before a spell is allowed to run.
- **Inner functions and closures:** `costs` is built from three nested functions, and the innermost one remembers the spell's cost.
- **Modules:** the game is split into `state`, `spells` and `goblin`, each with one job.
- **Packages:** the `Wizard` folder is a package, with relative imports (`from . import state`) between its files.

## Ideas for next steps

- Add more spells to the `spellbook` dictionary
- Make mana more of a tactical choice by tuning costs and regeneration
- Add different enemy types
- Build a `tkinter` or `pygame` version with buttons and health bars