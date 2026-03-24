from selectors import SelectSelector
from urllib import request

correct_username= "Test"
correct_password= "TestPassword"


Username= input("Enter your username: ")
Password= input("Enter your password: ")

if Username != correct_username:
    print("We cannot find account under this username" )
else:
    if Password != correct_password:
        print("Password does not match")
    else:
        print("Welcome" + Username)