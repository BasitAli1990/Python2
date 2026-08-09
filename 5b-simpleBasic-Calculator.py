print('''
    +   ADD
    -   Subtract
    *   Multiply
    /   Divide
''')

num1 = int(input("Enter the value 1: "))
num2 = int(input("Enter the value 2: "))

opr = input("Enter operator: ")

if opr == '+':
    print("Sum: ", num1 + num2)
elif opr == '-':
    print("Sub: ", num1 - num2)
elif opr == '*':
    print("Mul: ", num1 * num2)
elif opr == '/':
    print("Div: ", num1 / num2)
else:
    print("Invalid operator")
