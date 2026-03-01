def calc():
    print("1. Addition : ")
    print("2. subtraction : ")
    print("3. multiplication : ")
    print("4. Division : ")
    print("5. modulus : ")
    print("6 exponentiation : ")
    choice=input("Enter the choice (1-6): ")
    if choice in ["1","2","3","4","5","6"]:
        num1=float(input("enter the no :"))
        num2=float(input("enter the no :"))
        if choice=="1":
            print(f"{num1} + {num2} = {num1 + num2}")
        elif choice=="2":
            print(f"{num1} - {num2} = {num1-num2}")
        elif choice=="3":
            print(f"{num1} * {num2} = {num1 * num2}")
        elif choice=="4":
            if num2 !=0:
                print(f"{num1} / {num2} = {num1 / num2}")
            else:
                print("error divisible by zero!")
        elif choice=="5":
            if num2 != 0:
                print(f"{num1} % {num2} = {num1 % num2}")
            else:
                print("error divisible by zero!")
        elif choice=="6":
            print(f"{num1} ** {num2} = {num1 ** num2}")
    else:
        print("invalid choice")
    cont =input("want to countinue (y/n): ")
    print()
    if cont.lower()=="y":
        calc()
    else:
        print("program ended")
calc()
