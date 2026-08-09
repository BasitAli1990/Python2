import datetime #retun objects
from time import strftime

x = datetime.datetime.now()         #object date time
print(x)

#convert

# x = datetime.datetime(2021, 1, 18)
# print(x)

#strftime() give one value of date and time

m = x.strftime("%Y")
print(m)
n = x.strftime("%b")
print(n)
S = x.strftime("%S")
print(S)
H = x.strftime("%H")
print(H)