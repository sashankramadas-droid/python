#-------------------------while loop----------------------
#while loop is used to repeat the code till the condition is False
#so it keeps on going for condition  whcih is true.

#---------------4 imp things ---------
#1. start value ( loop  begins) : create variable and store start value in that
#2. stop(condition) : here we give condition to stop
#3. code
#4. increament/ decreament  of variable for the loop to keep 
#continue and stop

#syntax:
#variable=start
#while  variable <= last:
#  code
#  increament


#1. print all even numbers from 2 to 30

X=2
while X<=30:
    print(X)
    X += 2
#2. print all numbets divisible by 3 and 9 both from 1 to 100

a=9
while a<=100:
    print(a)
    a += 9
#-----------------------------------------------------

#------------------------break and continue keywords------------
#break is used to stop the loop and contimue is to restsrat teh loop
#while True: means infinite loop

#------------------------------------------------------------
#4. take input from user a password. correct password is good. 
#if use eneter the corrct password print correct else keep on asking till the time 
#correct password is given 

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

#---------------------------------for loop------------------------
#for loop is used to loop over the data(list, tuple, dictonary, range() it gives range of numbers)
#means if there is a code which we need to repeatly ise it over the data in list, tuple or dictonary
#It will be time taking so we have for loop. We tell about that code to for loop
#for loop uses taht code one by one on all values in list

#syntax:
#for i in listname/tupl/dictonary/range():
#   code

#1. create a list of random 10 numbers.  check whcjh no is even or odd

list1=[110000, 7777, 7777, 88888233, 78992929,62626626,8883, 255555, 24442]


for i in list1: # i goes inside list1 and value of i in first round is 
#110000, it comes oustode use given code if then, then again goes inside i value is 7777
#use if then on it, third value of i is .. keeps on going and loop stops once all values are done
# Range(len(list1)) 
    print(i[5])
    if i%2==0: #110000%2
        print(i, " is even")
    else:
        print(i, " is odd")
        

#2.
dict1={

'name' :'jj', 
'email' :'a@gmail.com', 
'marks' : '44'

}
#keys : values
#keys are the repsent meaning of value(label or variable)
#loop over dictonary and print values
# List : 0,1,2,3,4...
# i =  1 then 2 then 3 then 
for i in dict1.values():# i brings all values one by one
     print(i)


    