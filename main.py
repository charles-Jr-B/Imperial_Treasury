from models import BankAccount, Citizen, Noble, Treasury
def save_empire(citizens, treasury_balance):
    with open("empire_data.txt", "w") as file:
        file.write(f"TREASURY:{treasury_balance}\n")
        for c in citizens:
            role = "Noble" if isinstance(c, Noble) else "Citizen"
            file.write(f"{role}|{c.name}|{c.age}|{c.account.get_balance()}\n")
    print("Empire data archived")
def load_empire():
    treasury_balance = 0
    citizens = []
    try:
        with open("empire_data.txt", "r") as file:
            first_line = file.readline()
            if first_line:
                parts = first_line.strip().split(":")
                if len(parts) == 2:
                    treasury_balance = float(parts[1])
            for line in file:
                line = line.strip()
                if not line:
                    continue
                data = line.split("|")
                if len(data) == 4:
                    role, name, age, balance = data
                    if role == "Noble":
                        citizens.append(Noble(name, int(age), float(balance)))
                    else:
                        citizens.append(Citizen(name, int(age), float(balance)))
        print("Imperial data restored")
    except FileNotFoundError:
        print("No archive found. Starting a new one...")
    return treasury_balance, citizens
def main():
    initial_wealth, all_citizens = load_empire()
    my_treasury = Treasury()
    my_treasury.total_wealth = initial_wealth
    while True:
        print("""Welcome to the Imperial Treasury Menu:
1. Add a Citizen
2. Collect Global Tax
3. Get a report
4. Exit""")
        choice = input(": ")
        if choice == "1":
            print("--- Fill in the form ---")
            name = input("What is your name?: ")
            try:
                age = int(input("How old are you?: "))
                balance = float(input("What is your current account balance?: K"))
                new_citizen = Citizen(name, age, balance)
                all_citizens.append(new_citizen)
                print(f"Congratulation {name}! you have been added to the register")
            except ValueError:
                print("Both your age and account balance must be in numders.")
            print("""Press:
0. To Exit.
1. To return to the main menu""")
            choice = input(": ")
            if choice == "0":
                save_empire(all_citizens, my_treasury.total_wealth)
                print("Thank you for your time...")
                exit()
            elif choice == "1":
                continue
            else:
                print("Wrong option pal")
                continue
        elif choice == "2":
            try:
                rate = float(input("Enter the Global tax rate (e.g, 0.1 for 10%): "))
                my_treasury.global_tax_collection(all_citizens, rate)
                my_treasury.balance_report()
                print("That`s all. Thank you...")
            except ValueError:
                print("In numbers please!")
            print("""Press:
0. To Exit.
1. To return to the main menu""")
            choice = input(": ")
            if choice == "0":
                save_empire(all_citizens, my_treasury.total_wealth)
                print("Thank you for your time...")
                exit()
            elif choice == "1":
                continue
            else:
                print("Wrong option pal")
                continue
        elif choice == "3":
            print("="*100)
            print("------------------------------------ IMPERIAL FINACIAL REPORT --------------------------------------")
            print("="*100)
            my_treasury.balance_report()
            print("\n--- Citizen registry ---")
            if not all_citizens:
                print("There are currently no citizens in the registry")
            else:
                for person in all_citizens:
                    person.greet()
            print("="*100)
            print("""Press:
0. To Exit.
1. To return to the main menu""")
            choice = input(": ")
            if choice == "0":
                save_empire(all_citizens, my_treasury.total_wealth)
                print("Thank you for your time...")
                exit()
            elif choice == "1":
                continue
            else:
                print("Wrong option pal")
                continue
            exit()
        elif choice == "4":
            save_empire(all_citizens, my_treasury.total_wealth)
            print("Thanks for your time...")
            exit()
if __name__ == "__main__":
    main()