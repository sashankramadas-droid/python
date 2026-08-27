#---------------------------OOPS------------------------------------
#Object Oriented programming System.

#OOPS means here we think everything as an object. this conceot has been taken from real world

#This means like real world 
#where we have lot of objects around  us with soem properties(charcyertics, the way they look) and functions. 
#on it

#Now if we use objects concept also over here it will have autmatically have properties and 
#functions defined on it.

#eg : in game we have 4 player objects. ecah player has the properties and functions. 
#Now we use oject concepts to craete these 4 players so that we can have properties and functions 
#defined on it. 

#----------------------------------class---------------------------------
#class is a blueprint or design where we defined properties(using variables) and functions
#once  and then different objects reuse it again n again. 

#eg : in Real world we have laptop object. so first was designed and i desgning stage 
#it was decided what properties and function the laptop object will ahve  and a design 
# or simuation is developed. No with design it becomes easy to create so many laptop objects.


#Simlarly here design is called as class. Where all prop and functions are given . 
# from cne class we create so many objects.

#-------------------------where to use class and objects----------------
#eg : wheer we have multiple objects whcih share same propertie sand functions 
#(cutsomers for website), players for game, cutsomer for banking app, users or social

#Advatage of class
#1. reusability : define variable and functions once and obhects reuse it 
#2. code becomes organized as  all functions are grouped together in one class. 

#Function inside class are named as(called as) methods.

#--------------------------syntax to craete object, class, call function ----------------
#synatx for class 
#class classname:


#syntax for object:
#objectname=classname(value,  value..)

#synatx to call function (class) :
#objectname.functioname()

#syntax to call property
#objectname.variablename

#---------------------__init__()--------------------
#init () function is inbuilt function of class
#which is used to define properties of object (using variables).
#parameter init() function means variabkes defined as parameters
#they are connect to objects. so parameters are passed in init() function 
# and values are passed in objects.

#self keyword is used to define properties. 
#self is temporary keyword whcih is used to define object.
#eg: self.name

#later self keyword is used to replace with object.
#we are able to cal the variable with self keyword
#or object

#If any variable has common value then we can directly pass in init function
#all objects have same value
#-------------------------------------------------
#1. create class teacher. Define properties
#name, id, marks, school. craete a calculate func to claculate score

#self.variable are actual global vatriables 
#aavilake in all function to be use
class teacher:
    def __init__(self, name, id, marks, marks1 ):
        self.name = name
        self.math_marks = marks
        self.eng_marks = marks1
        self.id = id
        self.school='Marry John School'

    def calculate(self):
        r=self.math_marks + self.eng_marks
        print(f"The total marks are {r} out of 200 for teacher {self.name}")

teacher1 = teacher("John", "987", 67, 93)
print("The teacher name ", teacher1.name)
teacher1.calculate()
teacher2 = teacher("Mariane", "245", 92, 100)
print("The teacher name ", teacher2.name)
teacher2.calculate()
teacher3 = teacher("Jerry", "358", 53, 87)
print("The teacher name ", teacher3.name)
teacher3.calculate()
teacher4 = teacher("Bob", "823", 34, 45)
print("The teacher name ", teacher4.name)
teacher4.calculate()

