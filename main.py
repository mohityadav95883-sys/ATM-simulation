# ATM Simulation - Single File Version

balance = 1000
transactions = []

# ---------------- FUNCTIONS ----------------

def get_balance():
    return balance

def update_balance(amount):
    global balance
    balance += amount

def display_balance():
    print("\n💰 Current Balance:", get_balance())

def deposit():
    amount = float(input("Enter amount to deposit: "))
    update_balance(amount)
    transactions.append(f"Deposited ₹{amount}")
    print("✅ Deposit successful")

def withdraw():
    amount = float(input("Enter amount to withdraw: "))
    if amount <= get_balance():
        update_balance(-amount)
        transactions.append(f"Withdrew ₹{amount}")
        print("✅ Withdrawal successful")
    else:
        print("❌ Insufficient balance")

def show_statement():
    print("\n📄 Transaction History:")
    if not transactions:
        print("No transactions yet")
    else:
        for t in transactions:
            print(t)

# ---------------- MAIN PROGRAM ----------------

while True:
    print("\n====== ATM MENU ======")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Show Statement")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_balance()
    elif choice == "2":
        deposit()
    elif choice == "3":
        withdraw()
    elif choice == "4":
        show_statement()
    elif choice == "5":
        print("Thank you for using ATM 🙏")
        break
    else:
        print("⚠️ Invalid choice, try again")