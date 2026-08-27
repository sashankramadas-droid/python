#---------------------------Variable-------------------
#Varaibels are used to store values. 
#data : strings(all chaarcetrs), numbers(int, float), Boolean values(True/false)

#syntax(format) : variablename=value

#Rules
#1. variablename start with text, not numbers, later number can coe
#2. no space but can use  _ to seperate . no other special character used
#3. relevant variable name. acc to what data is stored

first_name="hello"
print(first_name)


#-----------------variables types--------------------
#1.single data type : strings, numbers, boolean values
#only single value is stored
#2.multil data typle : list, tuple, dictonary. allows 
#helps variable to store multiple data. 


#----------------different functions to convert ---------------
# integer : int()
# float : float()
# string : str()
#boolean : bool()

#-------------------------input()------------------
#input always takes input as string. 
#so whenever we  do any mathemamatical thing use int() or float

a=int(input("Enter number : "))
print(a)

#-------------------------------strings-----------------
#Strings menas all charcetrs(text, numbers, special) in " " or ''


#-------------------------joining of text with variable or variable with variable-------------
#, is used 

age=3
favourite="coding"
print("Your age is : ",age, "and i also love", favourite)

a=4
b=4
print("The add of numbers is :", a + b)

#-----------------------Quick Activity---------------------
"""

Create a Python program using variables, input(), and print().

Requirements:
Ask the birthday person's name.
Ask the friend's name.
Ask the birthday date.
Ask the birthday time.
Ask the party venue/address.
Ask for a contact number.
Print a beautiful birthday invitation card.
Example Output:
************************************
       BIRTHDAY INVITATION
************************************

Dear Rahul,

You are warmly invited to celebrate
Aarav's Birthday Party!

📅 Date : 25 December 2026
⏰ Time : 6:00 PM
📍 Venue: Green Garden Banquet Hall

We would love to celebrate this
special day with you.

For any queries, contact:
📞 9876543210

See you there!

************************************
"""
name = input ("Enter the birthday person's name : " )
friend_name = input("Enter the friend's name  : ")
birthday_date = input("Enter the birthday date : ")
birthday_time = input("Enter the birthday time : ")
adress  = input("Enter the adress of the party : ")
contact_number  = input("Enter the contact number : ")
print("*" * 40, "Birthday Invitation", "*" * 40)
print("Dear ", friend_name, ",\n")
print("You are warmly invited to celebrate\n", name, "'s Birthday Party!\n")
print(" Date : ", birthday_date)
print(" Time : ", birthday_time)
print(" Address : ", adress, "\n")
print("We would love to celebrate this special day with you.")
print("For any questions, contact : ", contact_number, "\n")
print("See you there!")



#---------------------------Assignment------------------
#Take a person's birth year and calculate their age.
#Take length and width of a rectangle and print its area.
#Take the side of a cube and print its volume.
#Take number of boys and girls in a class. Print:

#Total students
#Percentage of boys
#Percentage of girls




