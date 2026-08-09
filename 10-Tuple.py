#Tuple is an ordered data type
#works on index
#immutable can not not change the values/data
# no delete or update operations work

t = (10, 20, 30, 40, 50, 10, 10)
print(t)
a = t[3]
print(a)
 #Tuple can not be of single value
tp = ("python")
print(type(tp))

tp = ("python", "java")
print(type(tp))

#tuple iteration
#Tuple iterate using for loop
l = len(t)

for a in range(l):
    print(t[a])
#Second method
print("\n")
print("Second method")
for a in t:
    print(a)

# Functions, min, max, count, index, sum
print("\n Minimum value in tuple\n")
M = min(t)
print(M)

print("\n Maximum value in tuple\n")
mx = max(t)
print(mx)

#count
print("count function")
print(t.count(10))

#index
print("index")
print(t.index(10))

#sum
s = sum(t)
print(s)

s = sum(t, 10)
print(s)