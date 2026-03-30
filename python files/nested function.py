#nested function
def greet():
    def m1():
        return "hello"
    return m1()
print(greet())