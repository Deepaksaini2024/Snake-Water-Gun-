import random


'-1 for water'   "water to click  = w" 
'1 for snake'    "snake to click =  s"
'0 for gun'     "gun to click  = g"


computer = random.choice([-1,0,1])
youstr = input("Enter your choice : ")
youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "snake", -1: "water", 0: "gun"}
you = youDict[youstr]
print(f"you chose {reverseDict[you]}\ncomputer chose {reverseDict[computer]}")

if(computer == you):
    print("its a draw")

else:
    if(computer == -1 and you == 1):
        print("You win")
    elif(computer ==-1 and you == 0):
        print("you lost")
    elif(computer == 1 and you == -1 ):
        print("You lost")
    elif(computer == 1 and you ==0):
        print("you win" )
    elif(computer  == 0 and you == 1):
        print("you lost")
    elif(computer == 0 and you == -1):
        print("you win")
    else:
        print("some thing went wrong")
