#guess the number:

import random
jackpot = random.randint(1,100)
guess = int(input("Guess a number between 1 and 100: "))
counter =1

while guess != jackpot:
    if guess<jackpot:
        print("guess high number")
    else:
        print("guess low number")
    guess = int(input("Guess a number between 1 and 100: "))
    counter +=1

print("You guessed it: " ,jackpot)
print("You guessed it in ",counter , " times")
