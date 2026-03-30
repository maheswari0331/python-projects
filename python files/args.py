#argument
def addition(*args):
    return (sum(args))
print(addition(1,2,3,4))
#keyword arguments
def userdetails(name,age):
    print(f"name:{name},age:{age}")
userdetails(name="maheswari",age=31)

