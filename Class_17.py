'''Pizza shop
 items : cheese pizza, pepperoni pizza, soft drink, chicken pizza, vegetable pizza 
 Things to calculate: print the value of each item, and a .06 tax for every 1 dollar, print subtotal, (optional) tip, print total'''

from tkinter import *

s = Tk()
s.title("Pizza shop bill generator")
s.geometry("1000x600")
s.configure(bg="#ffffff")

Items = []   
Item_cost = []

def click():
    b = Tk()
    b.title("THE BILL")
    b.geometry("500x600")
    b.configure(bg="#ffffff")

    Label(b, text="Your Order:", font=("New Times Roman", 20, "bold"), bg="white").pack(pady=20)
    #zip it to cmbi etwo list whne we wnat to get items from bith list
    for item, cost in zip(Items, Item_cost): 
        Label(b, text=f"{item} : ${cost}", 
              font=("New Times Roman", 16), 
              bg="white").pack()
    Label(b, text=f"Total : {sum(Item_cost)}", 
              font=("New Times Roman", 16), 
              fg="black").pack()

    b.mainloop()



a = 0

def store(item_name, item_cost):
    global a
    Items.append(item_name)
    print("Added:", item_name)  
    Item_cost.append(float(item_cost))
    print(f"Item cost : $ {Item_cost[a]}")
    a += 1



title = Label(s, bg="white", font=("New Times Roman", 30, "bold"),
              fg="black", text="Sashank's Pizzeria")
title.grid(row=1, column=1, columnspan=5, pady=20)


Label(s, bg="white", font=("New Times Roman", 20), text="Enter your name: ").grid(row=2, column=1)

e1 = Entry(s, bg="white", font=("New Times Roman", 20), fg="black")
e1.grid(row=2, column=2)



cheese_pizza = Button(s, bg="orange", font=("New Times Roman", 20),
                      fg="black", text="Cheese Pizza", width=15, height=3,
                      command=lambda: store("Cheese Pizza", 5.67))
cheese_pizza.grid(row=3, column=1, padx=10, pady=20)

pepperoni_pizza = Button(s, bg="orange", font=("New Times Roman", 20),
                         fg="black", text="Pepperoni Pizza", width=15, height=3,
                         command=lambda: store("Pepperoni Pizza", 5.78))
pepperoni_pizza.grid(row=3, column=2, padx=10)

soft_drink = Button(s, bg="orange", font=("New Times Roman", 20),
                    fg="black", text="Soft Drink", width=15, height=3,
                    command=lambda: store("Soft Drink", 2.46))
soft_drink.grid(row=3, column=3, padx=10)

chicken_pizza = Button(s, bg="orange", font=("New Times Roman", 20),
                       fg="black", text="Chicken Pizza", width=15, height=3,
                       command=lambda: store("Chicken Pizza", 4.56))
chicken_pizza.grid(row=3, column=4, padx=10)

vege_pizza = Button(s, bg="orange", font=("New Times Roman", 20),
                    fg="black", text="Veggie Pizza", width=15, height=3,
                    command=lambda: store("Veggie Pizza", 7.89))
vege_pizza.grid(row=3, column=5, padx=10)



b1 = Button(s, bg="red", font=("New Times Roman", 20),
            width=10, height=2, text="Generate Bill", command=click)
b1.grid(row=4, column=1, pady=40)

s.mainloop()

