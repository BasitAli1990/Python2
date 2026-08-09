#single inheritance
class A:
    def displaya(self):
        print("Welcome to python programming A")

class B(A):
    def displayb(self):
        print("Welcome to python programming B")

obj = B()
obj.displaya()
obj.displayb()

#Multi level inheritance
class A:
    def displaya(self):
        print("Welcome to python programming A")

class B(A):
    def displayb(self):
        print("Welcome to python programming B")
class C(B):
    def displayc(self):
        print("Welcome to python programming C")

print("\n")
print("Multilevel Inheritance")
obj = C()
obj.displaya()
obj.displayb()
obj.displayc()