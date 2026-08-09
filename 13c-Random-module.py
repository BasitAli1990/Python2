import random

#randint generate a random number between two given number inclusive
n = random.randint(10, 20)
print(n)

#randrange it will not include second argument
n = random.randrange(3,9)
print(n) # not include 9

#randchoice
l = [10, 20, 30, 40]
lc = random.choice(l)
print(lc)

move = ["rock", "paper", "scissor"]
mc = random.choice(move)
print(mc)

#random    return floating number between 0 and 1
print("Random")
print(random.random())

# Shuffle; take a sequence and return that sequence in random order
random.shuffle(move)
print(move)

# uniform return a random float number between two parameters
u = random.uniform(3,9)
print(u)