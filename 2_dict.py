users = {
        "admin":"pass1234"
        }
username = input("Enter the username : ").lower()
password = input("Enter the password : ")
if(users.get(username)) == password:
    print("Logged in.....")
else:
    print("Access Denied")