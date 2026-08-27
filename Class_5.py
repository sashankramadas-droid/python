'''Take the input as marks. 
If the marks a between 90-100 then print exellent, 
if the marks are between 65-89 then print good'''

marks =  int(input("Enter you marks : "))
if marks>=90 and marks<=100:
    print("Execlent")
elif marks>= 100:
    print("That is not possible")
elif marks>= 65:
    print("good")
else:
    print("better luck next time")

'''Take a number from the user.
Check if the number is divisble by 2, then print even or else print odd '''

number = int(input("Enter a number : "))
if number%2 == 0:
    print("The number ", number, "is even")
else:
    print("The number ", number, "is odd")

'''Randomly generate a number in dice. if the number is six then generate another number. So if 3 6's apper back to back you lose'''
import random
a = random.randint(1, 6) 
while True:
    if a=="6":
        b = random.randint(1, 6)
        if b == "6":
            c = random.randint(1, 6)
            if c == "6":
                print("You lose")
                break
    else:
        print("The die landed on", a)
        a = random.randint(1, 6) 
        continue
''''''
