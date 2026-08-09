#input(), int(), float(), eval()
from numbers import Number

a = input("Enter a value: ")
print(a, type(a))

a = eval(a)

print(a, type(a))

a = int(a)

print(a, type(a))

a = float(a)

print(a, type(a))

x = input("Enter first value: ")
y = input("Enter second value: ")

print("Result before typecasting")
print(x+y)

x = eval(x)
y = eval(y)

print("Result after typecasting")
print(x + y)


