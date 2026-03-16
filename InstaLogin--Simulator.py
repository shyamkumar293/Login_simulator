print("              INSTAGRAM LOGIN")
import random
user_name=input("PLEASE ENTER USER_NAME :")
password=(input("ENTER PASSWORD :"))
if len(password) <6:
    print("YOUR PASSWORD IS WEEK\n      (create strong one)")
else:
    print("YOUR PASSWORD IS STRONG")

otp=random.randint(0000,9999)
print("OTP SENT : ",otp)
user_otp=int(input("ENTER OTP TO LOGIN :"))
if otp==user_otp:
    print("LOGIN SUCCESSFULL")
else:
    print("WRONG OTP\nTRY AGAIN")