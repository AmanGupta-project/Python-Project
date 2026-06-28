## Roll a dice
import random
target = random.randint(1,6)
while True:
    userChoice  = input("Enter a number from 1 to 6 0r Q: ")

    if(userChoice == "Q"):
        break

    userChoice = int(userChoice)

    if(userChoice == target):
        print("You Won the Match !!!!")
        break
    elif(userChoice > target):
        print("Wrong Input")
    else:
        print("Choose Again to Roll your dice")

print("Game Over !!")
    