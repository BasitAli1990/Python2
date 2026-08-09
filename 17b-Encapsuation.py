#Encapsulation Getter and Setter
class Student:
    def __init__(self):
        self.__name = ""
    def getname(self):  #getter
        return self.__name
    def setname(self, name):  #setter
        self.__name = name

obj = Student()
obj.setname("Testing")
name = obj.getname()
print(name)

# Encapsulation
#An object variables should not always be directly accessible.
#The methods can ensure the correct values are set. If an incorrect value is set,
#the method can return an error
print("\n\n Encapsulation")
class Student:
    __name="Ravi"       # __ is used to make variable private
    def __init__(self):
        print(self.__name)
        self.__displayinfo()
    def __displayinfo(self): #private method, can not be accessed
        print("welcome to python programming")

obj = Student()
#print(obj.__name) # private variable

# obj.__displayinfo()