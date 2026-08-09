#Implement Queue in List
l = []
while True: #infinite loop
    c = int(input('''
            1 Enqueue
            2 Dequeue
            3 Front Element
            4 Last Element
            5 Display Queue
            6 Exit
            '''))
    if c == 1:
        n = input("Enter the value: ")
        l.append(n)
        print(l)
    elif c == 2:
        if len(l) == 0:
            print("Empty Queue")
        else:
            p = l[0]
            print(p)
            del l[0]
            print(l)
    elif c == 3:
        if len(l) == 0:
            print("Empty Queue")
        else:
            print("First Value", l[0])
    elif c == 4:
        if len(l) == 0:
            print("Empty Queue")
        else:
            print("Last Value", l[-1])
    elif c == 5:
        print("Display Queue", l)
    elif c == 6:
        break
