#This program imitates a slot machine in a casino, generating random values and assigning images
#Ixbalanke Par
#Init
import random
import sys

def casino():
     
    print("Welcome to party casino!")
    money = 0

    ask = input("Do you want to play slot machine (yes or no). If you are new/have not loaded money, type load ")           #Gathers input and credits
    if ask == "yes" and money > 10:
        pass

    elif ask == "load":
        credit = int(input("How many credits do you want to input? Note: You must input in denominations of 20, 50, and 100: "))
        if credit == 20 or credit == 50 or credit == 100:
            money = credit + money
            print(f"You have {money - 10} credits")
        else:
            print("Invalid input, please try again!")
    else:
        print("Thanks for playing, either load more money or type yes to play!")
        sys.exit()


#----------------------------------------------------------------------------------------------------------------------------------------------------

    images = [7,'♥','☆','♦''♥','☆','♦']             #Generates symbols and chances
    while True:
        a = random.choice(images)
        b = random.choice(images)
        c = random.choice(images)

        print(f"""You landed on:
{a}, {b}, {c}""")
        if a == images[0] and b == images[0] and c == images[0]:
            print("You hit the Jackpot!!!")

            money = money - 10
            print(f"{money} credits")
            if money < 10:
                print("INSUFFICIENT FUNDS,LOAD MONEY")
                print("You have been kicked out due to insufficient funds, load money")
                break
        elif a == b and a == c:
            print("You got a small win")

            money = money - 10
            print(f"{money} credits")
            if money < 10:
                print("INSUFFICIENT FUNDS,LOAD MONEY")
                print("You have been kicked out due to insufficient funds, load money")
                break
        else:
            print("You lose :(")

            money = money - 10
            print(f"{money} credits")
            if money < 10:
                print("INSUFFICIENT FUNDS,LOAD MONEY")
                print("You have been kicked out due to insufficient funds, load money")
                break

        yay = input("Do you want to play again? (Yes or No?):  ")
        if yay == "Yes" or yay == "yes":
            continue
        else:
            sys.exit()



#Main
casino()
