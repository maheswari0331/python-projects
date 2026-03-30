def parent(func):
    def greet():
        print("hello world")
        func()
        print("welcome")
    return greet()
@parent
def child():
    print("enter to my world")
child()