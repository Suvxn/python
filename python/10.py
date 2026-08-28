#if-else statement
email= input("enter your email: ")
password = input("enter your password: ")

if email == "you@gmail.com" and password =="1234":
    print("welcome")
elif email == "you@gmail.com" and password != "1234":
    print("incorrect password")
    password = input("enter your password: ")
    if password == "1234":
        print("welcome")
    else:
        print("incorrect password")
else: print("incorrect")


