#guess the number
import random

target = random.randint(1, 100)

while True:
    userChoice = input("Guess the Target or Quit(Q) : ")
    if(userChoice == "Q"):
        break

    userChoice = int(userChoice)
    if(userChoice == target):
        print("Success : Correct Guess !!...")
        break

    elif(userChoice < target):
        print("Your number was too small. Take a bigger guess...")
    else:
        print("your number was too greater. Take a smaller guess...")



print("GAME OVER!!")
