print("Python Data Types")

#Mutable data types, List, Dictionary, byte array
#In these data types values cab be changed.
#Immutable Data types in which values can not be changed
#int, float, complex, string, tuple, set.
print("Number")
#integer
#float
#complex number

a = 5
print(a, type(a))
b = 5.5
print(b, type(b))
c = 2 + 5j
print(c, type(c))

print("String")

s = "This is a single line string"
print(s)
p = '''This is 
        multi line 
        string'''
print(p)

print(s, type(s))
print(p, type(p))

s = '10'
print(s, type(s))

#List order sequence of data mutable
print("List")

a = [1, 2.2, 'ws'] # can store any type of data
print(a)
print(type(a))
#mutable
a[1] = 5.5
print(a)

#Tuple Order sequence data type, immutable data type. fast acces as compare to list

t = (5, 'program', 1+3j) # more than one value
print(t, type(t))

# values can not be changed.
# t[2]=10.5 #error values cannot be changes
# t = (2) # can not hold single value

# tuple do not support updation so that is why it is fast.

print("Dictionary")
#Unorder key value pair data

d = {1: 'value', 'key':2} #key unique, value may be same
print(d, type(d))

d = {
    'course-name': 'python',
    'course-duration': 'two months'
}
print(d, type(d))

print(d['course-name'])
#mutable data type

d['course-name'] = 'javaScript'
print(d)

print("Sets")
#Unorder collection of items
#Every set element is unique and must be immutable

my_set = {1, 2, 3, 4}

print(my_set, type(my_set))

#Duplicate values not allowed,

s = {10, 20, 30, 10} #remove duplicate automatically
print(s)

#set elements can not be changeg.
