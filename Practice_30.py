import time

def start():
    global name
    name = input("What is your name : ")
    print(f"Hello {name}. Welcome to the hunt to the key back home!")
    print(f"You might be confused, {name}. You have been taken far from home and are now in the haunted forest.")
    print("You must find the key to take you back home.")
    print("You have 2 choices : ")
    print("Left")
    time.sleep(1)
    print("Or Right")
    time.sleep(1)

def PATH_1():
    print(f"You have picked the right choice, {name}.")
    print("Good job")
def PATH_2():
    print(f"How are we going to escape, {name}. This is going to be hard")
    print("There are 4 options : ")
    print("Accept deafeat")
    time.sleep(1)
    print("Follow the mysterious staircase")
    time.sleep(1)
    print("Try to climb the rock wall")
    time.sleep(1)
    print("Or panic")
    while True:
        choice_4 = int(input("What is your chocie ? 1, 2, 3, or 4 : "))
        if choice_4==1:
            print("Thats it. I guess....")
            break
        elif choice_4==2:
            print(f"The staircase was safe, {name}")
            print("The staircase lead to victory")
            print("Great Job!")
            break
        elif choice_4==3:
            print("You fell or the wall and broke your back")
            print("You stayed there for the rest of time")
            break
        elif choice_4==4:
            print("That got you no where")
            print("Thats it....")
            break
        else:
            print("Invalid. Please try agian")

def left_path():
    print("Oh no! look ahead. There are 2 paths to choose from.\n One with lions that have starved for a year.\n One with snakes that are 20 feet long")
    time.sleep(10)
    while True:
        choice_2 = int(input("Which one do you choose. Enter 1 for the first option. Enter 2 for the second : "))
        if choice_2==1:
            PATH_1() 
            break
        elif choice_2==2:
            right_path()
            break
        else:
            print("Invalid. Please try again")
            continue

def right_path():
    while True:
        print(f"Oh my, {name}. This is not going good. There is already a monster. Should we :")
        print("Run")
        time.sleep(1)
        print("Or fight")
        time.sleep(1)
        choice_3 = input("What is your choice : ").lower()
        if choice_3=="run":
            print("You made the right choice. You have ran and found the key.")
            print(f"Good job, {name}")
            break
        elif choice_3=="fight":
            print("Oh no! You have been thrown in the ditch by the monster")
            PATH_2()



def the1choice():
    while True:
        choice_1 = input(f"Which one do you choose, {name} : ").lower()
        if choice_1 == "left":
            left_path()
            break
        elif choice_1 == "right":
            right_path()
            break
        else:
            print("Invalid. Please try again")
            continue
        
start()
the1choice()
