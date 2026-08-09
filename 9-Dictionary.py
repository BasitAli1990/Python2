#Dictionary is un order dataset,
# works on key value pair
#Mutable data, data can be changed, deleted

d = {
    "name" : "Python",
    "Fee" : "8000",
    "Duration": "2 months"
}
# key is always unique
#used in database
print(d)

# get data from dictionary
print(d["name"])

#get each value of dictionary
#use for loop, does not use range, because no index number
for n in d:
    print(n, d[n])

#Dictionary functions
#get(), keys(), values(), items()
print("Dictionary functions: ")
print("get() function")

n = d.get("name") # same as d["name"]
print(n)

#keys
print("\n")
print("keys")
for a in d.keys():
    print(a)

#values
print("\n")
print("Values")
for a in d.values():
    print(a)

#items
#Print both values and keys
print("Items")
for a in d.items():
    print(a)

for a,b in d.items():
    print(a,b)

#Delete items from dictionary using del and pop keywords.
print("\n")
print("delete")

del d["Fee"]
print(d)

#pop works same as del.
#works on key, it delete and return deleted item

a = d.pop("name")
print(a)
print(d)

#dict create dictionary
print("\n")
print("dict()")
d = dict(name = 'Python', fee = 8000)
print(d)

#Update update the value of internal dictionary
d.update({'fee' : 10000})
print(d)

#Clear clear the dictionary
d.clear()
print(d)

#insert new value in dictionary

d['desc']= "This is Python Course"
print(d)

