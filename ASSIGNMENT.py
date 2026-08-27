"""
Pokémon Battle Game ⭐⭐⭐⭐⭐

Students can:

Choose a Pokémon
Battle enemies
Gain XP
Level up
Buy potions
Save progress

Concepts: OOP, inheritance, functions, loops, global variables,  random.

"""

import random

coins = 0
selected_pokemon = None

class Pokemon:
    def __init__(self, name, level, health, attack):
        self.name = name
        self.level = level
        self.health = health
        self.attack = attack
        self.max_health = health

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Level: {self.level}")
        print(f"Health: {self.health}")
        print(f"Attack: {self.attack}")

# Pokémon list
pokemon_list = [
    Pokemon("Pikachu", 12, 35, 55),
    Pokemon("Charizard", 36, 78, 84),
    Pokemon("Bulbasaur", 10, 45, 49),
    Pokemon("Squirtle", 10, 44, 48),
    Pokemon("Eevee", 12, 55, 55),
    Pokemon("Mewtwo", 70, 106, 110),
    Pokemon("Snorlax", 30, 160, 110),
    Pokemon("Jigglypuff", 8, 115, 45),
    Pokemon("Meowth", 10, 40, 45),
    Pokemon("Psyduck", 12, 50, 52),
    Pokemon("Gengar", 35, 60, 65),
    Pokemon("Lucario", 32, 70, 110),
    Pokemon("Greninja", 36, 72, 95),
    Pokemon("Togepi", 5, 35, 20),
    Pokemon("Machamp", 40, 90, 130)
]

def choose_pokemon():
    global selected_pokemon
    print("Choose your Pokémon:")
    for i, p in enumerate(pokemon_list, start=1):
        print(f"{i}. {p.name}")

    choice = int(input("Enter your choice (1-15): "))
    if 1 <= choice <= 15:
        selected_pokemon = pokemon_list[choice - 1]
        print(f"You have chosen {selected_pokemon.name}")
        selected_pokemon.display_info()
    else:
        print("Invalid choice.")
        choose_pokemon()

def battle():
    global coins
    enemy = random.choice(pokemon_list)
    enemy.health = enemy.max_health

    print(f"You are battling {enemy.name}!")
    print(f"{selected_pokemon.name} (Level {selected_pokemon.level}) vs {enemy.name} (Level {enemy.level})")

    while selected_pokemon.health > 0 and enemy.health > 0:
        # Player attacks
        damage = max(5, selected_pokemon.attack - enemy.level)
        enemy.health -= damage
        print(f"{enemy.name} takes {damage} damage! Health is now {enemy.health}.")
        if enemy.health <= 0:
            print(f"{enemy.name} has fainted! You win 10 coins!")
            coins += 10
            return

        # Enemy attacks
        damage = max(5, enemy.attack - selected_pokemon.level)
        selected_pokemon.health -= damage
        print(f"{selected_pokemon.name} takes {damage} damage! Health is now {selected_pokemon.health}.")
        if selected_pokemon.health <= 0:
            print(f"{selected_pokemon.name} has fainted! You lose the battle!")
            return

def gain_damage_xp():
    global coins 
    print(f"You have {coins} coins.")
    if coins < 5:
        print("You dont have enough coins to gain any XP.")
    attack_potions = int(input("How many attack potons do you want to use (5 coins each)?"))
    if attack_potions * 5 > coins:
        print("You dont have enough coins to buy that many potions.")
    else:
        coins -= attack_potions * 5
        selected_pokemon.attack += attack_potions * 5
        print(f"{selected_pokemon.name}'s attack is now {selected_pokemon.attack}.")

def level_up():
    answer = input("Riddle: What has a heart that doesn't beat? ")
    if answer.lower() == "a love letter":
        increase = random.randint(1, 10)
        selected_pokemon.level += increase
        print(f"{selected_pokemon.name} leveled up by {increase}! Level is now {selected_pokemon.level}.")
    else:
        print("Incorrect answer. No level up gained.")

def buy_potions():
    global coins
    print(f"You have {coins} coins.")
    if coins < 10:
        print("You don't have enough coins.")
        return

    num = int(input("How many potions (10 coins each)? "))
    cost = num * 10

    if cost > coins:
        print("Not enough coins.")
        return

    coins -= cost
    selected_pokemon.health = min(selected_pokemon.max_health, selected_pokemon.health + num * 20)
    print(f"You bought {num} potions! Health is now {selected_pokemon.health}.")

def quit_game():
    print("Thanks for playing!")
    selected_pokemon.display_info()
    exit()

def menu():
    print("WELCOME TO THE POKEMON BATTLE GAME!")
    print("1. Choose another Pokémon")
    print("2. Battle enemies")
    print("3. Gain Damage XP")
    print("4. Level up")
    print("5. Buy potions")
    print("6. Quit the game")

    choice = int(input("Enter your choice: "))
    if choice == 1:
        choose_pokemon()
    elif choice == 2:
        battle()
    elif choice == 3:
        gain_damage_xp()
    elif choice == 4:
        level_up()
    elif choice == 5:
        buy_potions()
    elif choice == 6:
        quit_game()
    else:
        print("Invalid choice.")

    menu()

choose_pokemon()
menu()
