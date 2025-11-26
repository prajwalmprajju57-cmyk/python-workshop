user_name=input("enter your name:")
if(user_name=="admin"):
    print("user_name is valid")
    password=input("enter password:")
    if(password=="user@123"):
        print("password is valid")
    else:
        print("login failed")
else:
    print("username is invalid")