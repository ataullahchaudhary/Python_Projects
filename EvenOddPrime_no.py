def even_odd_prime_no():
    while True:
        num = int(input("enter the number : "))
        if num%2==0:
            print(f"{num} is an even number.")
        else:
            print(f"{num} is an odd number")

        for i in range (2,num+1):
            if num % i==0:
                break
        if num == i:
            print(f"{num} is a prime num")
            print()
        else:
            print(f"{num} is not a prime num")
            print()

even_odd_prime_no()