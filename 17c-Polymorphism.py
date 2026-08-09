#Polymorphism means same function name but different signatures.
#
l = [10, 20, 30, 40]
print(len(l))
s = "Welcome"
print(len(s))       #len function has polymorphism

#function overloading

class Course:
    def displayinfo(self, name=''):
        print("Welcome to Python Programming" + name)

obj = Course()
obj.displayinfo()
obj.displayinfo('Python')

#function overriding
print("\n\n")
print("Function overriding")

class Course:
    def displayinfo(self):
        print("Welcome to Python Programming")

class IIP(Course):
    def displayinfo(self):
        super().displayinfo()     #call parent function
        print("Welcome to IIP")

obj = IIP()
obj.displayinfo()

# Function overloading, same name functions with different parameters
#Arguments, default, multiple arguments

class Area:
    def find_area(self, a=None, b=None):
        if a!=None and b!=None:
            print("Area of Rectangle", (a * b))
        elif a!=None:
            print("Area of square is", (a * a))
        else:
            print("Nothing to find")

obj1=Area()
obj1.find_area()
obj1.find_area(10)
obj1.find_area(10,20)

# Method Overriding
# Same name function, redefined in child class
print("\n\n")
print("Function overriding")
class A:
    def showData(self):
        print("I am in A class")
class B(A):
    def showData(self):
        print("I am in B class")

obj = B()
obj.showData()