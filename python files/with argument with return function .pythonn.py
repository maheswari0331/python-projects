suser="maheswari"
spassword="1234"
username=input("enter the usename:")
password=input("enter the password:")
def login(suser,spassword):
    if suser == username and spassword == password:
        return "login successful"
    else:
        return "invalid"
print(login(suser,spassword))
    


