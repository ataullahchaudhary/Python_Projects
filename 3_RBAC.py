# role based access control
while True:
    username=input("enter username:").lower()
    password=input("enter password:")
    print()
    def login(username,password):
        if username=='admin' and password=="admin123":
            print("admin")
            print()
        elif username=='editor' and password=="editor123":
            print("Editor")
            print()
        elif username=='user' and password=="user123":
            print("User")
            print()
        else:
            print("access denied.")
    login(username,password)