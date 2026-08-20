'''
1 for snake
-1 for water
0 for gun
'''
computer = -1
youstr = input("Enter your preference: ")
youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "s", -1: "w", 0: "g"}
you = youDict[youstr]

print(f"you chose {reverseDict[you]}\n computer chose {reverseDict[computer]}")

if (computer == you):
    print("It's a tie!")

else:
    if(computer == -1 and you == 1):
        print("You win")

    elif(computer == -1 and you == 0):
        print("You lose hehe!")

    elif(computer == 1 and you == -1):
        print("You lose hehe!")

    elif(computer == 1 and you == 0):
        print("You win")

    elif(computer == 0 and you == -1):
        print("You lose")

    elif(computer == 0 and you == 1):
        print("You win!")

    else:
        print("something is suspicious")
