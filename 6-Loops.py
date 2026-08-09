#For loop
print("Simple for loop")
print("for loop with range")

# range(5) # condition, start point 0, end point 4
#             # by default do 1 increment
# range(1, 6) #start point is 1 endpoint less than 6
# range(1, 10, 2) #start point is 1, endpoint 10, increment is 2
for n in range(5):
    print("value", n)

print("For with 2 parameters")

for n in range(5, 10):
    print("value", n)

print("For with 3 parameters")

for n in range(5, 10, 2):
    print("value", n)

print("Table of 2")

for a in range(1, 11, 1):
    print("2 * ", a, " = ", 2*a)

print("Reverse logic")

for a in range(11, 0, -1):
    print("2 * ", a, " = ", 2*a)

# While loop

print("While Loop")

#start
#condition
#increment/decrement

i=1 #start
while i <= 10: #condition
    # print("Hello")
    print("value: ", i)
    i = i + 1   #incremen, does not support i++
print(i)


