def calculator():
    num = int(input("Enter first num : "))
    num1 = int(input("Enter second num : "))
    operation = input("Enter (+,-,*,/) : ")
    if operation == "+":
        print(f"{num} {operation} {num1} =",num + num1)
    elif operation == "/":
        print(f"{num} {operation} {num1} =",num / num1)
    elif operation == "-":
        print(f"{num} {operation} {num1} =",num - num1)
    elif operation == "*":
        print(f"{num} {operation} {num1} =",num * num1)
calculator()