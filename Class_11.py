#---------------------------Inheritance-------------------
#Inheritance means when child takes aything from parent. 

#In coding here too when child class takes functions and varibles from 
#parent class or previous class this is inheritance. 

#if one class neeeds to craetea  function or variables whcih alreday exist
#then it can take it from their. 

#we need to conect two classes. 

#synatx to child class
#class childclassanme(parentclasaname):

#synatx to call variable 
#call init() in init() of child class

#parentclassname.__init__(self, variables)


#syntax to call function
#parentclassanme.functoname()

#Aatribbutes(properties) : created using vatiables in __init__()

#------------------------------------------------------------
#1. Create a class Employee with attributes name and salary. 
# Create a class Manager that inherits from Employee and adds a department attribute. 
# Display all details

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    
    def display(self):
        print(self.name, self.salary)
class manager(Employee):
    def __init__(self, department, name, salary):
        self.department=department
        Employee.__init__(self, name, salary)
    def d(self):
        Employee.display(self)


e=manager('HR', 'jj', 556)
e.d()







    