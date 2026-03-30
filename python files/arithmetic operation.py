a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
op=input("enter the operation(+,-,*,/):")
if op == "+":
    print("add the value:",a+b)
elif op == "-":
    print("subtract the value:",a-b)
elif op == "*":
    print("multiply the value:",a*b)
elif op == "/":
    print("divide the value:",a/b)
else:
    print("invalid operation")