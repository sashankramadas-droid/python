#--------------------tkinter-----------
#tkinter  is used to craete GUI graphical user interface. Desktop apps. / software. 

#Basic Structure :
#1. import tkinter
#2. craete screen : use Tk(). eg screename/variableame=Tk()
#3. give title : use screename.title("")
#4.  give size to the screen :  screename.geometry(widthxheight)
#5. widgets : labels, buttons
#6. use mainloop() at the end for all things to work forever. infinite loop

#--------------set position----------
#1. grid() : row and columns
#2. place(x, y) : set position anywhere

from tkinter import *

s=Tk()

s.title("happy")
s.geometry("1000x600")
s.configure(bg="#15ff00")


#Label : text

l1=Label(s, text="hi", bg="#15ff00",font=("New Times Roman", 20), fg="white")
l1.grid(row=6, column=2)

b1=Button(s, text="login", bg="#15ff00",font=("New Times Roman", 20), fg="#000000", width=6, height=4)
b1.grid(row=2, column=1)

e=Entry(s, )
e.grid(row=0, column=0, columnspan=3)


mainloop()
