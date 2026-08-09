#Set is unordered and un indexed data type.
#sets internal data can be deleted but can not be changed.
#set hold unique values.

s = {10, 20, 30}

#for loop is used to iterate each element of set

for a in s:
    print(a)

#Set functions
#Set, add, pop, remove, clear, discard, update

l = [10, 20, 30, 30]
print(type(l))
s = set(l)
print(s)
print(type(s))

#add
s.add(40)
print(s)

#pop, delete automatically or randomly an element.
s.pop()
print(s)

#remove delete an element, work on a value.
s.remove(20)
print(s)

#clear
s.clear()
print(s)

#update, value inside a set cannot be changed
s.update(l)
print(s)


