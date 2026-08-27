
''''
#-------------------Database------------
#Database mena sto store data we use  in  softwares or applications such as Mysql, sqlite, oracle...
#Sql(sql query language). 

#for bigg data(stpring customer data in e-commerce website, banking, student apps.. 
# where ever there is huge data or organizational level data is tehre)  we use those types of databases. 
#Text files are good but in tersm of performing operations is not that good.these databases  they have queries, 
#most important data over ere is stored in form of table, we can reterive , update, insert he data. 

#--------They use sql---------
#That means quersies will be sam almost so if we learn to work with one darabase we can easity work with other.

#--------sqlite--------
#sqlite is inbuilt database whcih is in the form of library. 


#------------basic Structure-------
#1. import library 
#2. use connect('data.db') to connect with database
#3. use corsur() to craete cursor which can actually executed the code. 
#4. create table. 
#syntax : sql="""CREATE TABLE if not exists  tb1(columnname1 datatype, )"""
#use cursor to execute command

#5. imsert data 
#syntax  : """INSERT into tablename(columnme1, column2....) values(data1.get(), dataa2.get()....)"""

#6. 
'''


from sqlite3 import *


con=connect("database.db")
s=con.cursor()

sql="""

create table if not exists TB1(
ID int,
Name text, 
Age int, 
Adress text

)"""

#thi stable query whcjh is in sql is executed by cursor
s.execute(sql)

#----------------------Insert data from entry box to database sqlite------------
#we get  data from eentrybox using .get()
#oass that database to Insert query
employees = []

def insert():
    try:
        global name_entry
        global Age_entry
        global ID_entry
        global Adress_entry
        global employees
        a=name_entry.get()
        b=Age_entry.get()
        c=ID_entry.get()
        d=Adress_entry.get()
        

        
        sql="""
        insert into TB1(ID, Name, Age, Adress) values(?, ?, ?, ?)
        
        """

        s.execute(sql, (c, a, b, d))# sql variables, data
        con.commit()
        print(f"ID : {c}, Name : {a}, Age : {b}, Adress : {d}")
    except:
        print("Something is wrong here.")


    #? is temporaty placeholder takem in  place of value whcih later is replaced

    #-------------------------------------------------------------

def reterive():
    global show_box
    global list_box
    a = show_box.get()
    sql = "SELECT * FROM TB1 WHERE ID=?"
    s.execute(sql, (a, ))
    r = s.fetchall()

    e = ""
    for i in r:
        e += f"ID: {i[0]}, Name: {i[1]}, Age: {i[2]}, Address: {i[3]}\n"

    list_box.insert(END, e)
    
def delete():
    #get the id from entrybox we want to delete and then use delete query.
    global show_box
    a=show_box.get()

    sql="""
      DELETE from TB1 where ID=?

    """
    s.execute(sql, (a, )) # since we want it should take as tuple
    con.commit()

def show_all():
    list_box.delete(0, END)
    s.execute("SELECT * FROM TB1")
    rows = s.fetchall()
    for i in rows:
        list_box.insert(END, f"ID: {i[0]}, Name: {i[1]}, Age: {i[2]}, Address: {i[3]}")

def Get():
    global show_box
    global name_entry
    global Age_entry
    global ID_entry
    global Adress_entry
    a = show_box.get()
    sql = "SELECT * FROM TB1 WHERE ID=?"
    s.execute(sql, (a, ))
    r = s.fetchall()
    for i in r :
        name_entry.insert(0, i[0])
        Age_entry.insert(0, i[1])
        ID_entry.insert(0, i[2])
        Adress_entry.insert(0, i[3])
        
def update():
    global Adress_entry
    global name_entry
    global Age_entry
    global ID_entry
    
    name = name_entry.get()
    age = Age_entry.get()
    id = ID_entry.get()
    Adress=Adress_entry.get()

    sql = "UPDATE TB1 SET Name=?, Age=? Adress=? WHERE ID=?"
    s.execute(sql, (name, age, id, Adress))
    con.commit()

import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import *

root = tb.Window(themename="flatly")
root.title("Employee App")
root.geometry("1430x1000")

# ---------------------------
# STYLES
# ---------------------------
style = tb.Style()

style.configure("Title.TLabel", font=("Segoe UI", 38), foreground="#2C3E50")
style.configure("Section.TLabel", font=("Segoe UI", 24), foreground="#2C3E50")
style.configure("Label.TLabel", font=("Segoe UI", 16), foreground="#2C3E50")
style.configure("Entry.TEntry", font=("Segoe UI", 15))
style.configure("Main.TButton", font=("Segoe UI", 16))

# ---------------------------
# TITLE BAR
# ---------------------------
title_frame = tb.Frame(root, bootstyle="light")
title_frame.grid(row=0, column=0, columnspan=3, sticky="ew", pady=25)

tb.Label(title_frame, text="Employee Tracker",
         style="Title.TLabel",
         bootstyle="light").pack(pady=10)

# ---------------------------
# LEFT PANEL (Inputs)
# ---------------------------
left_frame = tb.Frame(root, bootstyle="light")
left_frame.grid(row=1, column=0, padx=50, pady=20, sticky="n")

tb.Label(left_frame, text="Employee Details",
         style="Section.TLabel",
         bootstyle="light").pack(pady=15)

for label_text, var_name in [
    ("Name:", "name_entry"),
    ("Age:", "Age_entry"),
    ("ID:", "ID_entry"),
    ("Address:", "Adress_entry")
]:
    tb.Label(left_frame, text=label_text,
             style="Label.TLabel",
             bootstyle="light").pack(anchor="w", pady=(10, 0))

    entry = tb.Entry(left_frame, style="Entry.TEntry")
    entry.pack(pady=5)
    globals()[var_name] = entry

# ---------------------------
# CENTER PANEL (Buttons)
# ---------------------------
center_frame = tb.Frame(root, bootstyle="light")
center_frame.grid(row=1, column=1, padx=50, pady=20, sticky="n")

tb.Label(center_frame, text="Actions",
         style="Section.TLabel",
         bootstyle="light").pack(pady=15)

button_specs = [
    ("Add Employee", "success", insert),
    ("Remove Employee", "danger", delete),
    ("Show All", "info", show_all),
    ("Update Database", "warning", update),
    ("Get data to Update", "warning", Get),
    ("Show Employee", "primary", reterive),
]

for text, style_name, cmd in button_specs:
    tb.Button(center_frame, text=text,
              style="Main.TButton",
              bootstyle=style_name,
              command=cmd).pack(pady=12, fill="x")

# ---------------------------
# RIGHT PANEL (Search + List)
# ---------------------------
right_frame = tb.Frame(root, bootstyle="light")
right_frame.grid(row=1, column=2, padx=50, pady=20, sticky="n")

tb.Label(right_frame, text="Search",
         style="Section.TLabel",
         bootstyle="light").pack(pady=15)

show_box = tb.Entry(right_frame, style="Entry.TEntry", width=30)
show_box.pack(pady=10)

list_box = tb.Listbox(right_frame, font=("Segoe UI", 15), width=45, height=18)
list_box.pack(pady=20)

root.mainloop()




