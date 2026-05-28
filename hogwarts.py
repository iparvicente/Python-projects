#This program asks user for their name and assigns a coressponding hogwarts house based off character
#Hogwarts

#Init
import time
import random
#Functions

print("Welcome to Hogwarts")
def main():

    name = input("What is your name: ").lower()
    print("..")
    time.sleep(1)
    print("...")
    time.sleep(1)          #This string slows down the computers processing
    print("....")
    print( house(name) )


#This function checks a name and returns a house from harry potter
def house(name):
    if name == "harry" or name == "ron" or name == "hermoine":
         return "Welcome To Gryffindor"
    elif name == "newt" or name == "nymphadora" or name == "pomona":
         return "Welcome To Hufflepuff"
    elif name == "luna" or name == "cho" or name ==  "filius":
         return "Welcome To Ravenclaw"
    elif name == "voldemort" or name == "draco" or name ==  "severus":
         return "Welcome to Slytherin"


    else:
        list = ["Welcome To Gryffindor", "Welcome To Hufflepuff", "Welcome To Ravenclaw", "Welcome To Slytherin"]   #This string generates a random house to a random name

        random_item = random.choice(list)
        return random_item


#Main
main()
