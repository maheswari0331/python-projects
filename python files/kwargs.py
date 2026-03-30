example:1
def m1(**kwargs):
    for key,values in kwargs.items():
        print(f"{key}:{values}")
m1(name="mahe",age=31)
example:2
def userdetails(**kwargs):
    for key,values in kwargs.items():
        print(f"{key}={values}")
userdetails(locaton="pdkt",marital_status="married")