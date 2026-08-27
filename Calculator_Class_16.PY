from tkinter import *
s = Tk()
s.title("Calculator")
s.geometry("625x800")
s.configure(bg="#000000")

#e takes by user input as string
#so we use StringVar() to create variable

expression=" "

def press(num) :
    global expression
    expression = expression + str(num) # expression is previous number whcih we join with new number.  numb is new number 
    #+ sign is joining all number
    # put this all numbers in tkinter variable. from a automaticalky it goes to e since they are connected 
    a.set(expression)


a = StringVar()
e = Entry(s, bg="black", fg="white", font=("Segoe UI", 32, "bold"),width=14, textvariable=a) # connect
e.grid(row=0, column=1, columnspan=4, pady=20, padx=10)

def equal():
    global expression
    #eval() : evaluates the expression that menas check which is number and is sign, 
    # convert string to integer and performs operations
    
    r=eval(expression)
    a.set(r)

    expression=" "

def clear():
    global expression 
    expression=" "
    a.set(expression)

def cut():
    global expression
    expression=expression[:-1]#removes last item from right 
    a.set(expression)


#to exit : screen.destroy()


#----------------------How to call the function---------------
#Here in tkinter it does not exceots parameter function call . so we craetre lambda function.
#lambda function is same as normal def function.
#lambda function are withoutnames, used whne we want to put code but do not want to give name to it
#and whne we have single lime code with parameters in the rather  than creating def function
#when paremeter function are called in tkinter error comes so we call parameter function inside lambda function
#
#1 Parameter Function : command=lambda : functioname(values, values)
#2. Non parameter function : comand=functioname

#

#-----------------tkinter variables-------------------
#Like normal variables we have tkinter variables in tkinter. 
# It stores the input value given by user in tkinter widgets eeg: entrybox  input will come 
# in variable, checbox. in any form user gives input if we have tkinter variablke created for 
# that the value user gives saves in tkinter variables.
# vice versa is also possible so value we put in tkinter variables  using set() then it will go to widget

#Functions  used to creare tkinter variable : StringVar(), IntVar(), DoubleVar(), BoolVar()
#variablename=StringVar()

#-------------------------------------------


b1 = Button(s, text="1", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("1"))
b1.grid(row=10, column=1)

b2 = Button(s, text="2", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("2"))
b2.grid(row=10, column=2)

b3 = Button(s, text="3", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("3"))
b3.grid(row=10, column=3)

b4 = Button(s, text="4", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("4"))
b4.grid(row=20, column=1)

b5 = Button(s, text="5", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("5"))
b5.grid(row=20, column=2)

b6 = Button(s, text="6", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("6"))
b6.grid(row=20, column=3)

b7 = Button(s, text="7", bg="orange", font=("Segoe UI", 24, "bold"), fg="#000000", width=6, height=3, command=lambda : press("7"))
b7.grid(row=30, column=1)

b8 = Button(s, text="8", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("8"))
b8.grid(row=30, column=2)

b9 = Button(s, text="9", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("9"))
b9.grid(row=30, column=3)

b0 = Button(s, text="0", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("0"))
b0.grid(row=40, column=1)

b_minus = Button(s, text="-", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("-"))
b_minus.grid(row=10, column=4)

b_plus = Button(s, text="+", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("+"))
b_plus.grid(row=20, column=4)

b_mul = Button(s, text="x", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("X"))
b_mul.grid(row=30, column=4)

b_div = Button(s, text="\\", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("\\"))
b_div.grid(row=40, column=2)

b_equal = Button(s, text="=", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=equal)
b_equal.grid(row=40, column=3)

b_square = Button(s, text="x**", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("**"))
b_square.grid(row=40, column=4)

b_Dot = Button(s, text=".", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=lambda : press("."))
b_Dot.grid(row=10, column=5)

b_ClerAll = Button(s, text="AC", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=clear)
b_ClerAll.grid(row=20, column=5)

b_Backspace = Button(s, text="<", bg="orange", font=("Segoe UI", 24, "bold"),fg="#000000", width=6, height=3, command=cut)
b_Backspace.grid(row=30, column=5)




mainloop()

#Assignmnet
#score calculator
