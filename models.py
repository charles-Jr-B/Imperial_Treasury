class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        elif amount <= 0:
            print("Invalid withdrawal amount. Please enter a positive value.")
        else:
            print("Insufficient funds. Withdrawal amount exceeds current balance.")
    def get_balance(self):
        return self.balance
    def balance_summary(self):
        print(f"""Current Account Balance: K{self.balance}
Thank you for banking with us!""")
class Citizen:
    def __init__(self, name, age, balance):
        self.name = name
        self.age = age
        self.account = BankAccount(balance)
    def greet(self):
        print(f"Hello, my name is {self.name}, I am {self.age} years old and my current account balance is K{self.account.get_balance()}.")
    def work(self, hours, tax_rate=0.0):
        if hours <= 0:
            print("No work done. Please work harder next time.")
        elif hours > 8:
            print("The normal working hours are 8 hours. Please work within the normal working hours.")
        else:
            gross_earnings = hours * 10
            tax_amount = gross_earnings * tax_rate
            net_earnings = gross_earnings - tax_amount
            self.account.deposit(net_earnings)
            print(f"{self.name} worked for {hours} hours and earned K{gross_earnings}. With the subtraction of tax worth K{tax_amount}, your net earning comes done to K{net_earnings}")
            return tax_amount
class Noble(Citizen):
    def greet(self):
        print(f"Greetings, I am {self.name}, a Noble. I have a networth of K{self.account.get_balance()}.")
    def tax_collection(self, citizen, amount_rate):
        tax_collection = citizen.work(8, tax_rate=amount_rate)
        if tax_collection:
            self.account.deposit(tax_collection)
            print(f"Noble {self.name} collected K{tax_collection} in taxes from {citizen.name}.")
class Treasury:
    def __init__(self):
        self.total_wealth = 0
    def balance_report(self):
        print(f"The Empire currently holds K{self.total_wealth} in circulation.")
    def global_tax_collection(self, citizens, tax_rate):
        print("Global tax collection started...")
        session_total = 0
        for person in citizens:
            tax = person.account.get_balance() * tax_rate
            person.account.withdraw(tax)
            session_total += tax
            print(f"K{tax} worth of tax has been collected from {person.name}")
        self.total_wealth += session_total
        print(f"Total taxes collected during the Global Tax Collection is K{session_total}")