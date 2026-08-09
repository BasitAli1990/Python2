#Artimatic operators
x = 50
y = 30
print(x + y)
print(x / y)
print(x * y)
print(x - y)
print(x % y)
print(5 ** 2)           # 5*5
print(x // y)           #floor division

# Assingment operator

x = 5
y = 5
x += 5      #   x = x + 3 compound assingment operators
print(x)

#Comparison Operators

x = 5
y = 5

print(x == y)
print(3 != 2)
print(3 > 6)
print(3 < 6)
print(3 <= 6)
print(3 >= 6)

#Logical Operators          More than one comaprison

print((10 > 5) and (10 > 6))
print((10 > 5) or (10 < 5))
print(not True)

#Membership Operators
print("Membership Operators")
s1 = "Hello"
print('e' in s1)
print('h' not in s1) #Case sensitive
l = [10,20,30,40]
print(40 in l)
print(50 not in l)

print("Identity Operator")
#is == is not != similar
x = 10
y = 10
print(x is y)
print(x is not y)

print("Bitwise Operator")
# & AND | OR ^ XOR

x = 10
y = 8

#Binary of 10
print(bin(x))
print(bin(y))

print(x&y)
print(bin(x&y), x&y)

print(bin(x|y), x|y)

print(bin(x^y), x^y)