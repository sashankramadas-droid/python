from sqlite3 import *

con = connect("student_database.db")
s = con.cursor()
s.execute("DROP TABLE IF EXISTS Students")

sql = """
CREATE TABLE IF NOT EXISTS TB2(
ID INT,
Name TEXT,
Age INT,
Address TEXT
)
"""
s.execute(sql)

def insert():
    try:
        a = name_entry.get()
        b = Age_entry.get()
        c = ID_entry.get()
        d = Adress_entry.get()

        sql = "INSERT INTO TB2(ID, Name, Age, Address) VALUES(?, ?, ?, ?)"
        s.execute(sql, (c, a, b, d))
        con.commit()
        print(f"ID: {c}, Name: {a}, Age: {b}, Address: {d}")
    except Exception as e:
        print("Something went wrong:", e)

def retrieve():
    a = show_box.get()
    sql = "SELECT * FROM TB2 WHERE ID=?"
    s.execute(sql, (a, ))
    r = s.fetchall()

    e = ""
    for i in r:
        e += f"ID: {i[0]}, Name: {i[1]}, Age: {i[2]}, Address: {i[3]}\n"

    list_box.insert(END, r)
def update():
    global Adress_entry
    global name_entry
    global Age_entry
    global ID_entry
    
    name = name_entry.get()
    age = Age_entry.get()
    id = ID_entry.get()
    Adress=Adress_entry.get()

    sql = "UPDATE TB2 SET Name=?, Age=? Adress=? WHERE ID=?"
    s.execute(sql, (name, age, id, Adress))
    con.commit()
def Get():
    global show_box
    global name_entry
    global Age_entry
    global ID_entry
    global Adress_entry
    a = show_box.get()
    sql = "SELECT * FROM TB2 WHERE ID=?"
    s.execute(sql, (a, ))
    r = s.fetchall()
    for i in r :
        ID_entry.insert(0, i[0])
        name_entry.insert(0, i[1])
        Age_entry.insert(0, i[2])
        Adress_entry.insert(0, i[3])
def delete():
    #get the id from entrybox we want to delete and then use delete query.
    global show_box
    a=show_box.get()

    sql="""
      DELETE from TB2 where ID=?

    """
    s.execute(sql, (a, )) # since we want it should take as tuple
    con.commit()

def show_all():
    list_box.delete(0, END)
    s.execute("SELECT * FROM TB2")
    rows = s.fetchall()
    for i in rows:
        list_box.insert(END, f"ID: {i[0]}, Name: {i[1]}, Age: {i[2]}, Address: {i[3]}")


import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import *

# ---------------------------
# APP SETUP
# ---------------------------
# Changed theme to 'morph'
root = tb.Window(themename="morph") 
root.title("Student App")
root.geometry("1430x1000")

# ---------------------------
# STYLES
# ---------------------------
style = tb.Style()

# Added background="#ffffff" to all Label configurations to force them to blend with the white background
style.configure("Title.TLabel", font=("Segoe UI", 38), foreground="#2C3E50", background="#ffffff")
style.configure("Section.TLabel", font=("Segoe UI", 24), foreground="#2C3E50", background="#ffffff")
style.configure("Label.TLabel", font=("Segoe UI", 16), foreground="#2C3E50", background="#ffffff")

style.configure("Entry.TEntry", font=("Segoe UI", 15))
style.configure("Main.TButton", font=("Segoe UI", 16))

# ---------------------------
# TITLE BAR
# ---------------------------
title_frame = tb.Frame(root, bootstyle=LIGHT)
title_frame.grid(row=0, column=0, columnspan=3, sticky=EW, pady=25)
tb.Label(title_frame, text="Student Tracker", style="Title.TLabel", bootstyle=LIGHT).pack(pady=10)

# ---------------------------
# LEFT PANEL (Inputs)
# ---------------------------
left_frame = tb.Frame(root, bootstyle=LIGHT)
left_frame.grid(row=1, column=0, padx=50, pady=20, sticky=N)
tb.Label(left_frame, text="Student Details", style="Section.TLabel", bootstyle=LIGHT).pack(pady=15)

student_fields = [
    ("Name:", "name_entry"),
    ("Age:", "Age_entry"),
    ("Student ID:", "ID_entry"),
    ("Adress:", "Adress_entry")
]

for label_text, var_name in student_fields:
    tb.Label(left_frame, text=label_text, style="Label.TLabel", bootstyle=LIGHT).pack(anchor=W, pady=(10, 0))
    entry = tb.Entry(left_frame, style="Entry.TEntry")
    entry.pack(pady=5)
    globals()[var_name] = entry

# ---------------------------
# CENTER PANEL (Buttons)
# ---------------------------
center_frame = tb.Frame(root, bootstyle=LIGHT)
center_frame.grid(row=1, column=1, padx=50, pady=20, sticky=N)
tb.Label(center_frame, text="Actions", style="Section.TLabel", bootstyle=LIGHT).pack(pady=15)

button_specs = [
    ("Add Student", SUCCESS, insert),
    ("Remove Student", DANGER, delete),
    ("Show All", INFO, show_all),
    ("Update Database", WARNING, update),
    ("Get data to Update", WARNING, Get),
    ("Show Student", PRIMARY, retrieve),
]

for text, style_name, cmd in button_specs:
    tb.Button(center_frame, text=text, style="Main.TButton", bootstyle=style_name, command=cmd).pack(pady=12, fill=X)

# ---------------------------
# RIGHT PANEL (Search + List)
# ---------------------------
right_frame = tb.Frame(root, bootstyle=LIGHT)
right_frame.grid(row=1, column=2, padx=50, pady=20, sticky=N)
tb.Label(right_frame, text="Search", style="Section.TLabel", bootstyle=LIGHT).pack(pady=15)

show_box = tb.Entry(right_frame, style="Entry.TEntry", width=30)
show_box.pack(pady=10)

list_box = tb.Listbox(right_frame, font=("Segoe UI", 15), width=45, height=18)
list_box.pack(pady=20)

root.mainloop()
