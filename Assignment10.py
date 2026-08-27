"""
Employee Salary Calculator

Create an Employee class.

Store employee name, basic salary, and bonus.
Method to calculate total salary.
Display salary slip.



Movie Ticket Booking

Create a MovieTicket class.

Store movie name, seat number, and ticket price.
Method to print the ticket.
Calculate total cost for multiple tickets.



Restaurant Order System

Create a RestaurantOrder class.

Store food item, quantity, and price.
Calculate the bill.
Print an invoice.



Create a BankAccount class.

Store account holder and balance.
Methods:
Deposit money
Withdraw money
Check balance
Prevent withdrawal if balance is insufficient./0[]

"""
print("Practice 31: Employee OOP")
class employee:
    def __init__(self, name, salary, bonus):
        self.name = name
        self.salary = salary
        self.bonus = bonus
    def total_salary(self):
        TotalSalary = self.salary + self.bonus
        print(f"The total salary of {self.name} is {TotalSalary}")

e1 = employee("Nunya", 45.76, 5.46)
e1.total_salary()
e2 = employee("Steven", 50.76, 3.46)
e2.total_salary()
e3 = employee("Eve", 23.46, 2.46)
e3.total_salary()
e4 = employee("John", 35.56, 1.46)  
e4.total_salary()

print("Practice 32: Movie ticket OOP")
class MovieTicket:
    def __init__(self, name, SeatNumber, price):
        self.name = name
        self.SeatNumber = SeatNumber
        self.price = price
    def Printticket(self):
        print(f'''Name of movie : {self.name}
Seat number : {self.SeatNumber}
Price of ticket (in dollars) : {self.price}''')
        
MT1 = MovieTicket("Super Mario Bros", "A10", 24)
MT1.Printticket()
MT2 = MovieTicket("Super Mario Galaxy", "E4", 36)
MT2.Printticket()
MT3 = MovieTicket("Toy Story 5", "B9", 29)
MT3.Printticket()
        
print("Practice 33: Returaunt Order OOP")
class ResturauntOrder:
    def __init__(self, item, quantity, price):
        self.item = item
        self.quantity = quantity
        self.price = price
    def invoice(self):
        print(f'''Item : {self.item}
Quantity : {self.quantity}
Price : {self.price}''')
        
Order1 = ResturauntOrder("Fish", 3, 9.78)
Order1.invoice()
Order2 = ResturauntOrder("Bread", 6, 7.89)
Order2.invoice()
Order3 = ResturauntOrder("Chicken", 8, 34.97)
Order3.invoice()

print("Practice 34 : Bank Acount OOP")
class BankAccount:
    def __init__(self, holder, balance=0):
        self.holder = holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount}. New balance: ${self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return

        if amount > self.balance:
            print("Insufficient funds. Withdrawal blocked.")
        else:
            self.balance -= amount
            print(f"Withdrew ${amount}. New balance: ${self.balance}")

    def check_balance(self):
        print(f"Current balance: ${self.balance}")
        return self.balance

acc = BankAccount("Sashy", 100)
acc.deposit(50)
acc.withdraw(200)
acc.withdraw(80)
acc.check_balance()

        