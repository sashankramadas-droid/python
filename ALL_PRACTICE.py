print("----------------------------------------------------------WELCOME TO ALL PRACTICE-------------------------------------------------------------------------")
print("\n","-" * 50, "Class 1", "-" * 50)
print("Practice 1: Celsius to Fahrenheit Conversion")
c = float(input("Enter the amount of Celsius to convert to Fahrenheit : "))
f = (c * 9/5) + 32
print("The temperature in Fahrenheit is : ", f)

print("Practice 2: Square of a Number")
a  = float(input("Enter the number you want to be squared : "))
b = a ** 2
print("The square of", a, "is", b)

print("Practice 3: Area of a Rectangle")
l = float(input("Enter the length of the rectangle: "))
w = float(input("Enter the width of the rectangle: "))
a = l * w
print("The area of the rectangle is : ", a)

print("-" * 50, "Class 2", "-" * 50)
print("Practice 4: Age Calculation")
birth_year = int(input("Enter your birth year : "))
current_year = 2026
age = current_year - birth_year
print("Your age is : ", age)

print("Practice 5: Area of a Rectangle")
length = float(input("Enter the length of the rectangle : "))
width = float(input("Enter the width of the rectangle : "))
area = length * width
print("The area of the rectangle is : ", area)

print("Practice 6: Volume of a Cube")
side = float(input("Enter the side of the cube : "))
volume = side ** 3
print("The volume of the cube is : ", volume)

print("Practice 7: Percentage of Boys and Girls")   
boys = int(input("Enter the number of boys in the class : "))
girls = int(input("Enter the number of girls in the class : "))
total_students = boys + girls
percentage_boys = (boys / total_students) * 100
percentage_girls = (girls / total_students) * 100
print("Total students : ", total_students)
print("Percentage of boys : ", percentage_boys)
print("Percentage of girls : ", percentage_girls)

print("-" * 50, "Class 3", "-" * 50)
print("""
Guess the output
1. 7//2 ----> 1/49
2. 9>2 and 6<=6 ----> True
3. 8!=8 ----> False
4. 15%4  ----> .6
5. “3”+”3” ----> "33"
6. not (0<1) ----> False
7. 2 %2==0 or 3%2==0 ----> False
8. 5+8*2 ----> 21
""")

print("-" * 50, "Class 4", "-" * 50)
print("Practice 8: flip of a coin")
import random
coin_flips = [random.choice(['Heads', 'Tails']) for _ in range(10)]
heads_count = 0
tails_count = 0
for flip in coin_flips:
    if flip == 'Heads':
        heads_count += 1
    elif flip == 'Tails':
        tails_count += 1
print("heads count : ", heads_count)
print("tails count : ", tails_count)

print("Practice 9: Finding Hypotenuse of a Right-Angled Triangle")
import math
side_a = float(input("Enter the length of side a : "))
side_b = float(input("Enter the length of side b : "))
hypotenuse = math.sqrt(side_a ** 2 + side_b ** 2)
print("The length of the hypotenuse is : ", hypotenuse)

print("Practice 10: Drawing a Triangle")
import turtle
t = turtle.Turtle()
t.forward(100)
t.left(120)
t.forward(100)
t.left(120)
t.forward(100)
t.left(120)
turtle.done()

print("Practice 11: Calculating the number of days between two given dates")
year1  = int(input("Enter the first year : "))
month1 = int(input("Enter the first month : "))
day1   = int(input("Enter the first day : "))
year2  = int(input("Enter the second year : "))
month2 = int(input("Enter the second month : "))
day2   = int(input("Enter the second day : "))
years_diff = year2 - year1
months_diff = month2 - month1
days_diff = day2 - day1
print("The number of days between the two dates is : ", years_diff, "years", months_diff, "months", days_diff, "days")

print("Practice 12: Area of a Circle")
import math
radius = float(input("Enter the radius of the circle : "))
area = math.pi * radius ** 2
print("The area of the circle is : ", area)

print("Practice 13: Roll a Dice")
import random
dice_roll = random.randint(1, 6)
print("You rolled a : ", dice_roll)
if dice_roll == 6:
    print("You win!")
else:
    print("You lose!")

print("-" * 50, "Class 5", "-" * 50)
print("Practice 14: Rock.Paper.Scissors ")
while True:
    user_choice  = int(input("Enter 1 for rock, 2 for paper, 3 for scissors, and 4 for quit : "))
    comp_choice =  random.randint(1, 3)
    user_score = 0
    comp_score = 0
    if user_choice==1 and comp_choice==3:
        print("1 point for User")
        user_score += 1
        continue
    elif user_choice==2 and comp_choice==1:
        print("1 point for User")
        user_score += 1
        continue
    elif user_choice==3 and comp_choice==2:
        print("1 point for User")
        user_score += 1
        continue
    elif user_choice==1 and comp_choice==1:
        print("Draw game. No points")
        continue
    elif user_choice==2 and comp_choice==2:
        print("Draw game. No points")
        continue
    elif user_choice==3 and comp_choice==3:
        print("Draw game. No points")
        continue
    elif user_choice==1 and comp_choice==2:
        print("1 point for computer")
        comp_score += 1
        continue
    elif user_choice==2 and comp_choice==3:
        print("1 point for computer")
        comp_score += 1
        continue
    elif user_choice==3 and comp_choice==1:
        print("1 point for computer")
        comp_score += 1
        continue
    elif user_choice==4:
        if user_score>comp_score:
            print("You win")
            break
        elif user_score<comp_score:
            print("You lose")
            break
        elif user_score==comp_score:
            print("Its a...Tie")
            break

print("Practice 15: Leap year")
year = int(input("Enter the year : "))
if year%4 == 0:
    print(year, " is a leap year")
else:
    print(year, " isn't a leap year")

print("Practice 16: Finding the greatest")
Number_1 = float(input("Enter the first number : "))
Number_2 = float(input("Enter the second number : "))
Number_3 = float(input("Enter the third number : "))
if Number_1>Number_2 and Number_1>Number_3:
    print(Number_1, " is the greatest")
elif Number_2>Number_1 and Number_2>Number_3:
    print(Number_2, " is the greatest")
elif Number_3>Number_2 and Number_3>Number_1:
    print(Number_3, " is the greatest")
elif Number_1>Number_2 and Number_1==Number_3:
    print(Number_1, " and ", Number_3 , " are the greatest")
elif Number_1>Number_3 and Number_1==Number_2:
    print(Number_1, " and ", Number_2 , " are the greatest")
elif Number_2>Number_1 and Number_2==Number_3:
    print(Number_2, " and ", Number_3 , " ares the greatest")
elif Number_1==Number_2 and Number_1==Number_3:
    print("They are all the same value")

print("Practice 17: Is it triangle")
Side_a=float(input("Enter the length of the first side"))
Side_b=float(input("Enter the length of the second side"))
Side_c=float(input("Enter the length of the third side"))
#(Hint : a + b > c or b+c > a or c+a > b  then print triangle ) 
if a + b > c or b+c > a or c+a > b  :
    print("This is a triangle")
elif a + b > c and b+c > a or c+a > b  :
    print("This is a triangle")
elif a + b > c or b+c > a and c+a > b  :
    print("This is a triangle")
elif a + b > c and b+c > a and c+a > b  :
    print("This is a triangle")
else:
    print("This isn't a Triangle")

print("-" * 50, "Class 6", "-" * 50)
print("Practice 18: Numbers To stars")
Number = int(input("Enter a number : "))
count = 0
while count<=Number:
    print("*") 
    count += 1
print("Practice 19: Sum up the integers")
sum = 0

for i in range(1, 11):
    sum = sum + i

print("Sum of the first 10 integers is :", sum)

print("Pratice 20: Postive continuation negative is done")
while True:
    USER_INPUT = float(input("Enter a number : "))
    if USER_INPUT > 0:
        continue
    elif USER_INPUT == 0:
        print("Neutrual number. Doesn't meet standards")
    else:
        print("Ending... ")
        break



print("Practice 21: What's the password")
password = 57634
attempts = 0

while True:
    user_input = int(input("What is the password : "))
    if password == user_input:
        print("Password is correct")
        break

    attempts +=1
    if attempts<3:
        print("Password is incorect. ")
        continue
    if attempts>2:
        print("Access Denied. Too many Tries have been taken")
        break

print("Practice 22: Quit at exit")

input_234 = int(input("Enter 1 for add, 2 for subtract, 3 for exit : "))
while input_234!=3:
    input_234 = int(input("Enter 1 for add, 2 for subtract, 3 for exit : "))



print("Practice 23: Keep on asking")
while True:
    word = input("Enter a word : ")
    if word=="stop":
        print("ending...")
        break

print("Practice 24: square the number 'till 0 appears")
while True:
    square_number = float(input("ENTER the NUMBER : "))
    if square_number!=0:
        print(square_number**2)
    else:
        print("Ending...")
        break

print("Practice 24: valid or not valid marks")
while True:
    Marks = int(input("Enter you marks : "))       
    if Marks>= 0 and Marks<=100:
        print("Valid.")
    else:
        print("Invalid. Please Try agian.")
        break
print("Practice 25: Even numbers to 20")
for i in range(2, 20):
    if i%2==0:
        print(i)
print("Practice 26: Odd numbers to 15")
for i in range(1, 16):
    if i%2!=0:
        print(i)
print("Practice 27: 7 times table")
import math 
for i in range(7, 71):
    if i%7==0:
        print(i)
for i in range(1, 101):
    if i<=100:
        print(i)

print("-" * 50, "Class 7", "-" * 50)
print("Practice 28: Stairs")
for i in range(1, 11):
    print("*" * i)

print("Practice 29: and a dimond")

n = 10

for i in range(n):
    print(" " * (n - i) + "*")
    print(" " * (n - i) + "*" + " " * (2*i) + "*")

for i in range(n-1, -1, -1):
    print(" " * (n - i) + "*")
    print(" " * (n - i) + "*" + " " * (2*i) + "*")

print("-" * 50, "Practice project", "-" * 50)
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

print("-" * 50, "Class 10", "-" * 50)
print("Practice 31: Employee OOP")
class employee:
    def __init__(self, name, salary, bonus):
        self.name = name
        self.salary = salary
        self.bonus = bonus
    def total_salary(self):
        TotalSalary = self.salary + self.bonus
        print(f"The total salary of {self.name} is {TotalSalary}")

e1 = employee("Nunya", 45.76, 5.46)
e1.total_salary()
e2 = employee("Steven", 50.76, 3.46)
e2.total_salary()
e3 = employee("Eve", 23.46, 2.46)
e3.total_salary()
e4 = employee("John", 35.56, 1.46)  
e4.total_salary()

print("Practice 32: Movie ticket OOP")
class MovieTicket:
    def __init__(self, name, SeatNumber, price):
        self.name = name
        self.SeatNumber = SeatNumber
        self.price = price
    def Printticket(self):
        print(f'''Name of movie : {self.name}
Seat number : {self.SeatNumber}
Price of ticket (in dollars) : {self.price}''')
        
MT1 = MovieTicket("Super Mario Bros", "A10", 24)
MT1.Printticket()
MT2 = MovieTicket("Super Mario Galaxy", "E4", 36)
MT2.Printticket()
MT3 = MovieTicket("Toy Story 5", "B9", 29)
MT3.Printticket()
        
print("Practice 33: Returaunt Order OOP")
class ResturauntOrder:
    def __init__(self, item, quantity, price):
        self.item = item
        self.quantity = quantity
        self.price = price
    def invoice(self):
        print(f'''Item : {self.item}
Quantity : {self.quantity}
Price : {self.price}''')
        
Order1 = ResturauntOrder("Fish", 3, 9.78)
Order1.invoice()
Order2 = ResturauntOrder("Bread", 6, 7.89)
Order2.invoice()
Order3 = ResturauntOrder("Chicken", 8, 34.97)
Order3.invoice()

print("Practice 34 : Bank Acount OOP")
class BankAccount:
    def __init__(self, holder, balance=0):
        self.holder = holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return

        if amount > self.balance:
            print("Insufficient funds. Withdrawal blocked.")
        else:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")

    def check_balance(self):
        print(f"Current balance: ${self.balance}")
        return self.balance

BA1 = BankAccount("Sashy", 100)
BA1.deposit(50)
BA1.withdraw(200)
BA1.withdraw(80)
BA1.check_balance()

print("-" * 50, "Class 11", "-" * 50)
print("Practice 35: Teachers in schools")
class SchoolMember:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")


class Teacher(SchoolMember):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def display(self):
        super().display()
        print(f"Role: Teacher, Subject: {self.subject}")


class Student(SchoolMember):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

    def display(self):
        super().display()
        print(f"Role: Student, Grade: {self.grade}")

print("Practice 36: Shapes to inherit")
class Shape:
    def area(self):
        raise NotImplementedError("Subclasses should implement this method")


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def display(self):
        print(f"Rectangle width={self.width}, height={self.height}, area={self.area()}")


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

    def display(self):
        print(f"Triangle base={self.base}, height={self.height}, area={self.area()}")



teacher = Teacher("Alice", 40, "Mathematics")
student = Student("Bob", 16, "10th Grade")

teacher.display()
print()
student.display()
print()

rectangle = Rectangle(5, 3)
triangle = Triangle(4, 6)

rectangle.display()
triangle.display()

print("-" * 50, "PROJECT", "-" * 50)
print("Practice 37: Pokemon Battle")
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

 
#-----------------Assignment
print("Practice 38 ")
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




        







    










