def add(a, b):
    print(a+b)
add(6, 7)

def add1(a, b):
    return a + b
result = add1(3, 4)
print(result)
# When we return a value it stores the value in the code and make the varible global

#---------------Scope of varibles---------------

#Local vaiables are thse variables let say if we create any variables 
#oustisde teh function, chnages done inside function are aplicable 
#only inside function, after it comes oustide the function, the chnages done in 
#function does notw ork


#Global variable : we use global keyword inside the function for variables 
#so chaanges done inside function are visisble or applicable even outside the function 
#or to other functions as well


#Local variables 
a=3
def yiu():
    a = 9
    print("Inside", a) # 9

yiu()
print(a) #3



#Global variable
a=3
def yy():
    global a
    a=8
    print(a) #8

yy()
print(a) # 8

