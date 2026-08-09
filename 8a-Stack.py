#Implement stack and queue operations using list data type.
#Implement stack and queue operations using list data type.
l = []
while True: #infinite loop
    c = int(input('''
            1 Push Elements
            2 Pop Elements
            3 Peek Element
            4 Display Stack
            5 Exit
            '''))
    if c == 1:
        n = input("Enter the value")
        l.append(n)
        print(l)
    elif c == 2:
        if len(l) == 0:
            print("Empty Stack")
        else:
            p = l.pop()
            print(p)
            print(l)
    elif c == 3:
        if len(l) == 0:
            print("Empty Stack")
        else:
            print("Last Stack Value", l[-1])
    elif c == 4:
        print("Display Stack", 1)
    elif c == 5:
        break
