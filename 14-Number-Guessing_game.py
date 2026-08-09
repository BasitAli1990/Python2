import random

Cnumber = random.randrange(1, 101)
Unumber = int(input("Enter your number: "))

if Unumber > Cnumber:
    print("Computer Number: ", Cnumber)
    print("Your guess number is too high: ")
elif Unumber < Cnumber:
    print("Computer Number: ", Cnumber)
    print("Your guess number is too low: ")
else:
    print("Computer Number: ", Cnumber)
    print("Your guess number is equal: ")