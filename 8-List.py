#List is a mutable data type, elements can be changed and deleted.

l = [12, 13, 14, 15, 16]
print(type(l))
print(l[2])

m = [1, 2, 3, [4, 5, 6]]  #nested list
print(m[3][2])
print(l[0:2]) # print 0 and 1 index number
print(l[0:])

print(l[0::2])

list = ["Hello", 2, True, ["Hello", "world"], [3, 4, 5]] #list can store muliple data types
print(list)

print(l[-1::-1])

#List iteration through loop

l = [10, 20, 30, 40, 50]

t = len(l)
print(t)

for a in range(t):
    print(l[a])

for a in l:
    print(a)

#Reverse method

for a in range(t-1, -1, -1):
    print(l[a])

# List comprehension
#APPend data in list
l = []
for a in range(1, 101):
    l.append(a)

print(l)

n = [a for a in range(1, 101)]  #list comprehension formula

print(n)

n = [a for a in range(1, 101) if a % 2 == 0]  #filter only even numbers
print(n)

s = "hello"
d = [g for g in s]
print(d)

#List functions
# delete , del, pop, remove, clear

l = [20, 30, 40, 50]
print(l)

del l[1]
print(l)

# del only remove element
# pop delete and return element
a = l.pop(2)
print(a)
print(l)

#remove work on value
l.remove(40)
print(l)

#Clear delete all list elements

l.clear()
print(l)

#update list element

l = [20, 30, 50]
l[0] = 10
print(l)

#insert insert any value at any index
#inser(index, value)
l.insert(0,30)
print(l)

#append add data at the end
l.append(70)
print(l)
n = [20,30,40]
l.append(n)
print(l)

#extend append internal value
fruits = ["Apple", "Banana", "Cherry"]
cars = ["volvo", "Honda", "BMW"]
fruits.extend(cars)

print(fruits)

#count, max, min, sort, reverse, index
#count used in list and strings

l = [10, 20, 30, 10]
c = l.count(10)
print(c)

m = max(l)
print("Maximum value", m)

n = ["Hello", "World"]
m = max(n)
print(m)

#min
mn = min(l)
print(mn)

mn = (min(n))
print(mn)

#sort
l.sort()
print(l)
names = ["Zahid", "Sohail", "Abid", "Basit", "Aslam"]
names.sort()
print(names)

#reverse
l.reverse()
print(l)

#index
print(names.index("Sohail"))

#Iterate over 2+ plus lists same time. zip function

l = [10, 20, 30, 40, 50]
l1 = [3, 4, 77, 88, 99]

t = len(l)

for a,b in zip(l, l1):
    print(a,b)

for h in range(t):
    print(l[h], l1[h])

# program to convert string to list
n = input("Enter the value: ")
l = n.split()
print(l)

l = []
for a in range(1,4):
    n = input("Enter the value " + str(a) + ": ")
    l.append(n)
print(l)


