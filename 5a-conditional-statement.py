condition = True
if(condition):
     print("The condition is true;")
else:
    print("The condition is false")

#Odd/Even number

a = 22
if a % 2 == 0:
    print("The number is even")
    print("I belong to if block statements")
else:
    print("The number is odd")

#elif for more than 1 condition or comparison

percentage = input("Enter percentage: ")
percentage = eval(percentage)

if percentage >= 90:
    print("A+ Grade")
elif percentage >= 80:
    print("A Grade")
elif percentage >= 70:
    print("C Grade")
else:
    print("F Grade")


