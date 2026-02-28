'''create 2 users  where each have diffrent accounts
and they have to enter the pin to get acces 
if they enter wrong pin 3 times msg come tommorrow
'''

Users = {
    "user1": "1234",
    "user2": "7867"
}

balances = {
    "user1": 100000,
    "user2": 768383
}

statement = []
attempt = 0
while attempt < 3:
    pin = input("Enter your PIN : ")
    found = False

    for user, user_pin in Users.items():
        if pin == user_pin:
            balance = balances[user]
            print(f"Welcome {user}!")
            found = True
            break

    if found:
        break
    else:
        attempt += 1
        print("Wrong attempt! Try Again")

if attempt == 3:
    print("Wrong PIN entered 3 Times!Try Again Tommorrow")
    exit()
print("1.ENGLISH")
print("2.HINDI")

while True:
    language = input("select your language! (english/hindi) : ").lower()

    if language == "english" or language == "1":
        print("you selected english!")
        break

    elif language == "hindi" or language == "2":
        print("Aapne hindi bhasha chuni hai!")
        break

    else:
        print("please select your language!")
while True:
    print("1.savings")
    print("2.current")

    Account_type = input("select your bank type (savings/current) : ").lower()
    if Account_type == "savings" or Account_type == "1":
        print("you selected savings account!")
        break

    elif Account_type == "current" or Account_type == "2":
        print("you selected current account!")
        break
    else:
        print("invalid input")
while True:
    choice = input("withdraw or deposit or check balance or transactions (w/d/cb/t): ").lower()
    if choice == "w":
        amount = int(input("Enter the amount : "))

        if amount > balance:
            print("Insufficient balance! Please Deposit Money")
        else:
            balance -= amount
            statement.append(f"withdrawn {amount}")
            print("money withdrawn", amount)
            print("balance", balance)

    elif choice == "d":
        amount = int(input("Enter the amount :"))
        balance += amount
        statement.append(f"deposited {amount}")
        print("Money deposited", amount)
        print("balance", balance)

    elif choice == "cb":
        print(balance)

    elif choice == "t":
        print("\n transaction history")
        for s in statement:
            print(s)

    else:
        print("Invalid choice")