def strength_check():
    while True:
        password_strength =input("enter the password:")
        special_c="@#$%^*&!(){}[];:'""~"
        if len(password_strength)<=7:
            print("password too short please remember it should contain atleast 8 digits")
            # not any used because it serches for all the missing things and c is used to check every character
        elif not any(c.isalpha() for c in password_strength):
            print("password is weak add alphabets")
        elif not any(c.isdigit() for c in password_strength):
            print("password weak add digits")
        elif (all(c in special_c for c in password_strength)):
            print("password weak only sc please it should also contain alpha and digits")
        else:
            print("strong password created")
            break
strength_check()