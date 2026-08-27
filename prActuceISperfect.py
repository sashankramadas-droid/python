
#-----------------Assignment
#Student Report Card

'''Store:

Student names in a list
Each student's (Math, Science, English) marks in a tuple
Store everything in a dictionary
Print the average marks of each student.'''

Student_names = ["Alice", "Bob", "Charlie"]
student_alice_GRADES = (85, 90, 88)
student_bob_GRADES = (78, 82, 80)
student_charlie_GRADES = (92, 88, 90)
Student_marks = {
    Student_names[0]: student_alice_GRADES,
    Student_names[1]: student_bob_GRADES,
    Student_names[2]: student_charlie_GRADES
}

print("Student Report Card:")
print(Student_names[0], "'s average :", (student_alice_GRADES[0] + student_alice_GRADES[1] + student_alice_GRADES[2]) / 3)
print(Student_names[1], "'s average :", (student_bob_GRADES[0] + student_bob_GRADES[1] + student_bob_GRADES[2]) / 3)
print(Student_names[2], "'s average :", (student_charlie_GRADES[0] + student_charlie_GRADES[1] + student_charlie_GRADES[2]) / 3)

#Quiz Game

'''Store questions in a list.
Store correct answers in a dictionary.
Store (score, total questions) in a tuple.'''

questions = [
    "What is the capital of France? : ",
    "What is 2 + 2? : ",
    "What is the largest planet in our solar system? : ",
    "What is the capital of India? : ",
    "What is the square root of 16? : ",
    "What is the chemical symbol for water? : ",
    "What is the capital of Germany? : "
    
]
correct_answers = {
    questions[0]: "paris",
    questions[1]: "4",
    questions[2]: "jupiter",
    questions[3]: "new delhi",
    questions[4]: "4",
    questions[5]: "h2o",
    questions[6]: "berlin"
}

User_score = 0
total_questions = len(questions)
for i in range(total_questions):
    User_input = input(questions[i-1]).lower()
    if User_input == correct_answers[questions[i-1]]:
        User_score += 1
    elif User_input != correct_answers[questions[i-1]]:
        User_score += 0
    else:
        print("Invalid input. Please answer the question.")


stats = (User_score, total_questions)
print(f"Your score is {stats[0]} out of {stats[1]}.")

# Create a game inventory where


'''
A list stores all collected items.
A dictionary stores each item's damage points.
A tuple stores the player's (health, level, coins).

Allow the player to:

Add a new item.
Remove an item.
Display the strongest weapon.
Print the player's stats.
Show the complete inventory.'''
global inventory
inventory = ["Sword", "Shield", "Bow", "Dagger", "Axe", "Spear", "Mace", "Crossbow", "Staff", "Wand"]
global damage_dict
damage_dict = { "Sword": 10, "Shield": 5, "Bow": 8, "Dagger": 6, "Axe": 12, "Spear": 9, "Mace": 11, "Crossbow": 7, "Staff": 4, "Wand": 3 }
def menu():
    while True:
        print("Game Inventory Menu:")
        print("1. Add a new item")
        print("2. Remove an item")
        print("3. Display the strongest weapon")
        print("4. Print player's stats")
        print("5. Show complete inventory")
        print("6. Exit")
        user_choice = input("Enter your choice (1-6): ")
        if user_choice == "1":
            item_name = input("Enter the name of the item: ")
            damage_points = int(input("Enter the damage points of the item: "))
            inventory.append(item_name)
            damage_dict[item_name] = damage_points
            print(f"{item_name} added to inventory with {damage_points} damage points.")
        if user_choice == "2":
            item_name = input("Enter the name of the item to remove: ")
            if item_name in inventory:
                inventory.remove(item_name)
                del damage_dict[item_name]
                print(f"{item_name} removed from inventory.")
            else:
                print(f"{item_name} not found in inventory.")
        if user_choice == "3":
            if damage_dict:
                strongest_weapon = max(damage_dict, key=damage_dict.get)
                print(f"The strongest weapon is {strongest_weapon} with {damage_dict[strongest_weapon]} damage points.")
            else:
                print("Inventory is empty.")
        if user_choice == "4":
            player_stats = (100, 5, 50)  
            print(f"Player's stats - Health: {player_stats[0]}, Level: {player_stats[1]}, Coins: {player_stats[2]}")
        if user_choice == "5":
            print("Complete inventory:")
            for item in inventory:
                print(f" - {item}: {damage_dict.get(item, 0)} damage points")
        if user_choice == "6":
            print("Exiting the program.")
            break
menu()
#Create a menu-driven program that lets the user:

list_items = [1, 7, 3, 749, 909984, 4, 5, 567, 9, 10]
def MENU():
    while True:
        print("Menu(Number driven):")
        print("1. Add an item")
        print("2. Remove an item")
        print("3. Search for an item")
        print("4. Sort the list")
        print("5. Display the list")
        print("6. Exit the program")
        user_choice = input("Enter your choice (1-6): ")
        if user_choice == "1":
            item_to_add = int(input("Enter the item to add: "))
            list_items.append(item_to_add)
            print(f"{item_to_add} added to the list.")
        if user_choice == "2":
            item_to_remove = int(input("Enter the item to remove: "))
            if item_to_remove in list_items:
                list_items.remove(item_to_remove)
                print(f"{item_to_remove} removed from the list.")
            else:
                print(f"{item_to_remove} not found in the list.")
        if user_choice == "3":
            item_to_search = int(input("Enter the item to search for: "))
            if item_to_search in list_items:
                print(f"{item_to_search} found in the list.")
            else:
                print(f"{item_to_search} not found in the list.")
        if user_choice == "4":
            list_items.sort()
            print(list_items)
        if user_choice == "5":
            print("Current list:", list_items)
        if user_choice == "6":
            print("Exiting the program.")
            break

MENU()
'''Add an item
Remove an item
Search for an item
Sort the list
Display the list
Exit the program'''

