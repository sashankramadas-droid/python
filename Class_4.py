#-------------------------------Libraries--------------------
# Library is pre written code where different functions classes are there whcih we can use it in our code. 
#so when python was created it had linite functions and classes. So may gaming, AI, 
#random, math functions were introducted later. Thta is hwy all these functions are in 
#seperate python file (whcih we calle as library) where all functiins and classes are there 
# which we can use it our code. They are directly not teher inside python language
#like input(), int().. functions so to use the functions from library 
#we first need to connect with the library using import keyword
#to keep all functions are sepearet different libraries are used like pygame has all gam functins, 
#turtle all drawing and game functions, random all random function, math library all math functions

#-------------------Three ways to connect with library--------------
#1. import libraryname : in this whenever we use any function we wlays write libraryanme with that.
#this imports all functions
#syntax : librartanme.functioname()

#-----------------------------random--------------------
import random
#1. randint() : generates random integer between given range

a=random.randint(1, 30)#one number is generated and number change everytime
print(a)


#2. from libarryname import * : this whenever we use functiin we do not write any libraryname
#syntax : functioname()
#* means all functions are imported

#--------------------------------math----------------------
from math import *

#1. sqrt() : finds square root

a=sqrt(16)
print(a)

#3. from libraryname import functiiname : this import only 1 function and no libraryname is required along with function

from collections import Counter
#Counter is used to count the occurrences of each element in a list

list1=[12, 10, 16,78, 90, 78, 90, 67,78, 12, 101,10]

print(Counter(list1))

#-------------------------Turtle-------------------
import turtle

#1. craete pen (turtle) objects to draw
#2. foward(step) and backward() to move
#3. left(angle), right(angle) to chnage angle
#4. done() at the end always used to make screen dispaly forever
#square
#bt defaukt pen is down, use down() if we used up() before
pen = turtle.Turtle()
pen.forward(100)
pen.left(90)
pen.forward(100)
pen.left(90)
pen.forward(100)
pen.left(90)
pen.forward(100)
pen.left(90)

pen.down()

print(pi) # gives value 3.14
