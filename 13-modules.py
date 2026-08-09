#built in modules, functions, variables or class collection
#module is predefined, also known as library
# User defined module
#module.py
import module13a    #simple module import
from module13a import sum   #import sum function only
import module13a as m       # making alias

print(module13a.sum(10,20))
print(sum(10, 20))

print(m.mul(20,10))