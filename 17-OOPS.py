#Class is a blueprint of object
#Class is a template
class DemoClass:
    a = 10          #variables
    #methods
    def sumvalue(self):         #self is itself an object, like this
        print(20 + 30)


demoobject = DemoClass()  #creating object of class
demoobject1 = DemoClass() #multiple objects can be created
print(demoobject.a)
print(demoobject1.a)
demoobject.sumvalue()

#Methods and constructors
#constructor is a method, called automatically as object created
class E:
    a = 10
    def __init__(self):
        print("Welcome to Python programming")
    def showvalue(self):
        print(self.a)
        self.c = self.a * self.a
        print(self.c)

    def showvalue1(self):
        print("Welcome to Programming")

    def sumvalue(self, a,b):
        print(a + b)

obj2 = E()
obj3 = E()
obj = E()
obj.showvalue() # value cannot be accessed without permission of self
obj.sumvalue(10,10)

#
