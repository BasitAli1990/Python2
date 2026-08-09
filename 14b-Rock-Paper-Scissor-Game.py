import random

l = ["rock", "paper", "scissor"]

ucount = 0
ccount = 0

while True:
    uc = int(input('''
        Game Start ......
        1   Yes
        2   No | Exit
        '''))
    if uc == 1:
        for a in range(1, 6):
            userInput = int(input('''
                1   Rock
                2   Scissor
                3   paper
                '''))
            if userInput == 1:
                uChoice = "rock"
            elif userInput == 2:
                uChoice = "scissor"
            elif userInput == 3:
                uChoice = "paper"
            else:
                print("Invalid choice")

            cChoice = random.choice(l)
            if cChoice == uChoice:
                print("Computer Choice: ", cChoice)
                print("User Choice: ", uChoice)
                print("Game draw")
                ucount = ucount + 1
                ccount = ccount + 1
                print("Player: ", ucount, " Computer: ", ccount)
            elif (uChoice == "rock" and cChoice == "scissor") or (uChoice == "paper" and cChoice == "rock") or (uChoice == "scissor" and cChoice == "paper"):
                print("Computer Choice: ", cChoice)
                print("User Choice: ", uChoice)
                print("You win")
                ucount = ucount + 1
                print("Player: ", ucount, " Computer: ", ccount)
            else:
                print("Computer Choice: ", cChoice)
                print("User Choice: ", uChoice)
                print("Computer win")
                ccount = ccount + 1
                print("Player: ", ucount, " Computer: ", ccount)
        if ucount > ccount:
            print("Computer: ", ccount, " Player: ", ucount)
            print("User win the round")
        elif ccount < ucount:
            print("Computer: ", ccount, " Player: ", ucount)
            print("Computer wins the round")
        elif ccount == ucount:
            print("Computer: ", ccount, " Player: ", ucount)
            print("Round drawn")
        ucount = 0
        ccount = 0
    else:
        break