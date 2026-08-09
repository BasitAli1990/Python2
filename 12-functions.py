#inbuild function
#ser defined functions
#simple functions, functions with arguments, return functions

def simpleAdd():
    print("Welcome to coding fourm")

simpleAdd()

#Functions with argumentation
#Functions return values

def sumData(a, b):
    return a + b

a = int(input("Enter first value: "))
b = int(input("Enter second value: "))
c = sumData(a, b)
print(c)

def sum(a, b=20): #default arguments
    print(a+b)

sum(10)
