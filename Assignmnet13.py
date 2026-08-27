"""

Create a Class: ShoppingCart

The class should manage all shopping cart operations.

Data Members:

The class should contain:

cart – to store all items added to the cart.

Each item should store:

Item name
Item price
Item quantity
Class Methods:
1. __init__()
Initialize an empty shopping cart.
2. add_item(name, price, quantity)
Add a new item to the cart.
If the item already exists, increase its quantity.
Store item details:
Name
Price
Quantity
3. remove_item(name)
Remove an item from the cart using its name.
Display an appropriate message if the item does not exist.
4. update_quantity(name, quantity)
Update the quantity of an existing item.
Do not allow invalid quantities.
5. calculate_total()
Calculate and return the total price of all items.

Formula:

Total Price = Item Price × Quantity
6. show_cart()
Display all items in the cart.
Show:
Item name
Price
Quantity
Total price of each item

Example:

Laptop   50000   1   50000
Mouse      800   2    1600
7. remove_all_items()
Clear all items from the cart.
8. checkout()
Generate the final bill.
Display:
Purchased items
Total amount
Final payable amount
Tkinter GUI Requirements

Create a graphical interface using Tkinter.

The GUI should contain:

Input Fields:
Item Name Entry Box
Price Entry Box
Quantity Entry Box
Buttons:
1. Add Item Button
Takes input from the user.
Calls add_item() method.
2. Remove Item Button
Removes the selected item.
Calls remove_item() method.
3. Update Quantity Button
Updates the quantity of an item.
4. Show Cart Button
Displays all cart items in the GUI.
5. Calculate Total Button
Displays the total price.
6. Checkout Button
Shows the final bill.
7. Clear Cart Button
Removes all items from the cart.





"""


from tkinter import *
from tkinter import messagebox

class ShoppingCart:
    def __init__(self):
        self.cart = []   

    def add_item(self, name, price, quantity):
        
        for item in self.cart:
            if item["name"] == name:
                item["quantity"] += quantity
                return

       
        self.cart.append({
            "name": name,
            "price": price,
            "quantity": quantity
        })

    def remove_item(self, name):
        for item in self.cart:
            if item["name"] == name:
                self.cart.remove(item)
                return True
        return False

    def update_quantity(self, name, quantity):
        if quantity <= 0:
            return False

        for item in self.cart:
            if item["name"] == name:
                item["quantity"] = quantity
                return True
        return False

    def calculate_total(self):
        total = 0
        for item in self.cart:
            total += item["price"] * item["quantity"]
        return total

    def show_cart(self):
        if not self.cart:
            return "Cart is empty."

        output = ""
        for item in self.cart:
            total_price = item["price"] * item["quantity"]
            output += f"{item['name']}   {item['price']}   {item['quantity']}   {total_price}\n"
        return output

    def remove_all_items(self):
        self.cart.clear()

    def checkout(self):
        if not self.cart:
            return "Cart is empty."

        bill = "----- FINAL BILL -----\n"
        for item in self.cart:
            total_price = item["price"] * item["quantity"]
            bill += f"Name : {item['name']}   Price : {item['price']}   Quantity : {item['quantity']}   Total : {total_price}\n"

        bill += f"\nTOTAL PAYABLE: {self.calculate_total()}"
        return bill



cart = ShoppingCart()

root = Tk()
root.title("Shopping Frenzy 🛒")
root.geometry("700x600")
root.configure(bg="#1c43ac")

Label(root, text="Shopping Frenzy 🛒", font=("Arial", 28, "bold"), bg="white").pack(pady=20)

# Input fields
frame = Frame(root, bg="#1c43ac")
frame.pack(pady=10)

Label(frame, text="Item Name:", font=("Arial", 16), bg="#1c43ac", fg="white").grid(row=0, column=0, padx=10)
name_entry = Entry(frame, font=("Arial", 16))
name_entry.grid(row=0, column=1)

Label(frame, text="Price:", font=("Arial", 16), bg="#1c43ac", fg="white").grid(row=1, column=0, padx=10)
price_entry = Entry(frame, font=("Arial", 16))
price_entry.grid(row=1, column=1)

Label(frame, text="Quantity:", font=("Arial", 16), bg="#1c43ac", fg="white").grid(row=2, column=0, padx=10)
quantity_entry = Entry(frame, font=("Arial", 16))
quantity_entry.grid(row=2, column=1)

# Output box
output_box = Text(root, height=15, width=60, font=("Arial", 14))
output_box.pack(pady=20)


# -----------------------------
# Button Functions
# -----------------------------
def add_item():
    try:
        name = name_entry.get()
        price = float(price_entry.get())
        quantity = int(quantity_entry.get())

        cart.add_item(name, price, quantity)
        messagebox.showinfo("Success", "Item added!")
    except:
        messagebox.showerror("Error", "Invalid input!")


def remove_item():
    name = name_entry.get()
    if cart.remove_item(name):
        messagebox.showinfo("Removed", f"{name} removed.")
    else:
        messagebox.showerror("Error", "Item not found.")


def update_quantity():
    try:
        name = name_entry.get()
        quantity = int(quantity_entry.get())

        if cart.update_quantity(name, quantity):
            messagebox.showinfo("Updated", "Quantity updated.")
        else:
            messagebox.showerror("Error", "Invalid quantity or item not found.")
    except:
        messagebox.showerror("Error", "Invalid input!")


def show_cart():
    output_box.delete("1.0", END)
    output_box.insert(END, cart.show_cart())


def calculate_total():
    total = cart.calculate_total()
    output_box.delete("1.0", END)
    output_box.insert(END, f"Total Price: {total}")


def checkout():
    output_box.delete("1.0", END)
    output_box.insert(END, cart.checkout())


def clear_cart():
    cart.remove_all_items()
    output_box.delete("1.0", END)
    output_box.insert(END, "Cart cleared!")


# -----------------------------
# Buttons
# -----------------------------
button_frame = Frame(root, bg="#1c43ac")
button_frame.pack()

Button(button_frame, text="Add Item", font=("Arial", 16), command=add_item).grid(row=0, column=0, padx=10, pady=10)
Button(button_frame, text="Remove Item", font=("Arial", 16), command=remove_item).grid(row=0, column=1, padx=10)
Button(button_frame, text="Update Quantity", font=("Arial", 16), command=update_quantity).grid(row=0, column=2, padx=10)

Button(button_frame, text="Show Cart", font=("Arial", 16), command=show_cart).grid(row=1, column=0, padx=10, pady=10)
Button(button_frame, text="Calculate Total", font=("Arial", 16), command=calculate_total).grid(row=1, column=1, padx=10)
Button(button_frame, text="Checkout", font=("Arial", 16), command=checkout).grid(row=1, column=2, padx=10)

Button(root, text="Clear Cart", font=("Arial", 16), bg="red", fg="white", command=clear_cart).pack(pady=10)

root.mainloop()
