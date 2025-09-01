# Guess the Number

import random 
target=random.randint(1,100)
while True:
    userchoice=input("Guess the target or Quit : ")
    if(userchoice== "Quit"):
        break
    
    user_Choice= int(userchoice)
    if(user_Choice == target):
        print("Success : Correct Guess!!")
        break
    elif(user_Choice < target):
        print("Your number was too small.Take a bigger guess..")
    else:
        print("Your number was too big.Take a smaller guess..")


print("\n------GAME OVER------\n")