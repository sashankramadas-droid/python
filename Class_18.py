
#employee app in tkinter

from tkinter import *

root = Tk()
root.title("Employee App")
root.geometry("700x600")
root.configure(bg="#5c2b2b")

Label(root, text="Employee Tracker", font=("Arial", 32), bg="#5c2b2b", fg="white").grid(row=0, column=0)

Label(root, text="Employee Name:", font=("Arial", 16), bg="#5c2b2b", fg="white").grid(row=1, column=0)
name_entry = Entry(root, font=("Arial", 16))
name_entry.grid(row=1, column=1)

Label(root, text="Employee Age:", font=("Arial", 16), bg="#5c2b2b", fg="white").grid(row=2, column=0)
Age_entry = Entry(root, font=("Arial", 16))
Age_entry.grid(row=2, column=1)

show_box = Listbox(root, font=("Arial", 16), width=40, height=10)
show_box.grid(row=7, column=0, columnspan=2, pady=20)

class EmployeeData:
    def __init__(self):
        self.storage = []

    def add(self):
        name = name_entry.get()
        age = Age_entry.get()
        self.storage.append({"Name": name, "Age": age})

    def lock(self):
        a = self.name2_entry.get()
        found = False
        for i in self.storage:
            if i["Name"] == a:
                self.storage.remove(i)
                found = True
                break
        if not found:
            print(a, "not found")

    def remove(self):
        Label(root, text="State the name:", font=("Arial", 16), bg="#5c2b2b", fg="white").grid(row=5, column=0)
        self.name2_entry = Entry(root, font=("Arial", 16))
        self.name2_entry.grid(row=5, column=1)
        Button(root, text="Lock", font=("Arial", 16), command=self.lock).grid(row=6, column=0, padx=10, pady=10)

    def show_all(self):
        show_box.delete(0, END)
        if len(self.storage) == 0:
            show_box.insert(END, "No employees found")
        else:
            for emp in self.storage:
                show_box.insert(END, f"Name : {emp['Name']} - Age : {emp['Age']}")

a = EmployeeData()

Button(root, text="Add Item", font=("Arial", 16), command=a.add).grid(row=3, column=0, padx=10, pady=10)
Button(root, text="Remove Item", font=("Arial", 16), command=a.remove).grid(row=4, column=0, padx=10, pady=10)
Button(root, text="Show All", font=("Arial", 16), command=a.show_all).grid(row=3, column=1, padx=10, pady=10)

mainloop()
