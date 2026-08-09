#Strings
print("Strings")
s1 = "Single line string"
s2 = '''
        multi line strings
'''
print(s1, type(s1))
print(s2, type(s2))

# String index number similar as array, value of string charachter
# Strings are immutable

w = "Welcome to python programmming course"
print(w[0])
print(w[11])

print(w[-2])  #Reverse traversing

#String Slicing
#through string slicing we can get more than one character.

print(w[0:7])
print(w[0:])
print(w[0::2]) #return every alternate value increment of 2
print(w[-1:8:-2])
print(w[-1:-8])

#string Iteration
#separating each letter, for loop, using string length.

w = "Welcome to python development"
t = len(w) #length of string
print(t)

for a in range(t):
    print(w[a])

# w = w[-1::-1] # reverse string
# print(w)

for a in range(t-1, -1, -1):
    print(w[a])

#Python strings functions

s = "Hello, I am Basit Ali"
l = s.lower()
print(l)

u = s.upper()
print(u)

t = s.title()
print(t)

c = s.capitalize()
print(c)

# Python more string functions

s = "Hello Python is very intersting course"
print("find()")
print(s.find('e')) #give index number of e
print(s.find("el")) #Return starting address of el
print(s.find('e', 2)) # start finding of index e from 2 index onward

print("index()")

print(s.index('e')) #Give index of e
# print(s.index('z'))

print("isalpha()")
print(s.isalpha())
print(s.isdigit())

d = "123"
print(d.isdigit())

a = "abcd"

print(a.isalpha())

an = "123abc"
print(an.isalnum())

#Some more functions of strings
#chr and ord
#chr takes ascii value and give character value,
#ord reverse the process
print("chr()")
print(chr(65))
print(chr(89))
print(chr(90))

print(ord('y'))

#Format string function
txt1 = "Welcome to {} python {} programing".format("hello",20)
print(txt1)

txt2 = "Welcome {0} to python {1} programming".format(20, "hello")
w = "Welcome {a} to {b} wscube".format(a = 30, b = 40)
print(w)
w = "Welcome {a:10} to {b} wscubetech".format(a = 30, b = 40)
print(w)
w = "Welcome {a:<10} to {b} wscubetech".format(a = 30, b = 40)
print(w)
w = "Welcome {a:<10} to {b:^30} wscubetech".format(a = 30, b = 40)
print(w)

