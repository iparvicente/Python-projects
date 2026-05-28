#This program allows the user to interact and see their pokemons evolution
#Pokemon

import time
import random

#This program allows the user to interact and see their pokemons evolution
#Pokemon
import time
import random
#Init
global pokemon_level
pokemon_level = 0
global pokemon_name
#Functions & Variables
def pokegame():
    pokemon1()
    pokemon2()
    pokemon3()
    choice1()
def pokemon1():
    print((r"                  _,........_\n"))
    print((r"              _.-'    ___    `-._\n"))
    print((r"           ,-'      ,'   \\       `.\n"))
    print((r"_,...    ,'      ,-'     |  ,\"\"\":`._.\n"))
    print(("/     `--+.   _,.'      _.',',|\"|  ` \\`\n"))
    print(("\\_         `\"'     _,-\"'  | / `-'   l L\\\n"))
    print((r" `\"---.._      ,-\"       | l       | | |\n"))
    print((r"     /   `.   |          ' `.     ,' ; |\n"))
    print((r"    j     |   |           `._`\"\"\"' ,'  |__\n"))
    print((r"    |      `--'____          `----'    .' `.\n"))
    print((r"    |    _,-\"\"\"    `-.                 |    \\\n"))
    print((r"    l   /             `.               F     l\n"))
    print((r"     `./     __..._     `.           ,'      |\n"))
    print((r"       |  ,-\"      `.    | ._     _.'        |\n"))
    print((r"       . j           \\   j   /`\"\"\"      __   |          ,\"`.\n"))
    print((r"        `|           | _,.__ |        ,'  `. |          |   |\n"))
    print((r"         `-._       /-'     `L       .     , '          |   |\n"))
    print((r"             F-...-'          `      |    , /           |   |\n"))
    print((r"             |            ,----.     `...' /            |   |\n"))
    print((r"             .--.        j      l        ,'             |   j\n"))
    print((r"            j    L       |      |'-...--<               .  /\n"))
    print((r"            `     |       . __,,_    ..  |               \\/\n"))
    print((r"             `-..'.._  __,-'     \\  |  |/`._           ,'`\n"))
    print((r"                 |   \"\"       .--`. `--,  ,-`..____..,'   |\n"))
    print((r"                  L          /     \\ _.  |   | \\  .-.\\    j\n"))
    print((r"                 .'._        l     .\\    `---' |  |  || ,'\n"))
    print((r"                  .  `..____,-.._.'  `._       |  `--;\"I'\n"))
    print((r"                   `--\"' `.            ,`-..._/__,.-1,'\n"))
    print((r"                           `-.__  __,.'     ,' ,' _-'\n"))
    print((r"                                `'...___..`'--^--' mh\n"))
def pokemon2():
    print((r"                                  ,--..\n"))
    print((r"                                 /     `.\n"))
    print((r"                                /|       `.\n"))
    print((r"                               / |        |\n"))
    print((r"                              /  j        |\n"))
    print((r"                             /  |         `\n"))
    print((r"                            '  ,'          \\\n"))
    print((r"                          ,'                L\n"))
    print((r"                         /                  +\n"))
    print((r"                       .:.                   .      `\n"))
    print((r"                    ,\"`.  `.       ,..-._    +\n"))
    print((r"                    |  |`.  L     '   _.'`.   .\n"))
    print((r"                    j  `.,\\ '    | ,.' |  +.  +\n"))
    print((r"                   '`.    |,'    |\" `\"\"   / `, .\n"))
    print((r"                  |   `\"\"'/      `-.____.'    \\|\n"))
    print((r"                ,'|     ,'                     Y\n"))
    print((r"               /  |    /                      '|\n"))
    print((r"              /   |  ,'                     ,' +\n"))
    print((r"             /    \\-'                      /    `\n"))
    print((r"            /    /                       ,'      `\n"))
    print((r"           .     ,`'-.                 ,'         L\n"))
    print((r"            \\   /     \\               /            .\n"))
    print((r"               /      `               \\            |\n"))
    print((r"             `/          _,            `          ,'\n"))
    print((r"              |                         `       ,'\n"))
    print((r"              |           \"'             `.   ,'\n"))
    print((r"              j         -\"'               |`-'\n"))
    print((r"             /                           /'/\n"))
    print((r"            /           ,               / /\n"))
    print((r"           /            '              j /\n"))
    print((r"         .' ___                        '/\n"))
    print((r"         |-'   `\"`-.                  '/\n"))
    print((r"         '          \\                .'\n"))
    print((r"       ,\"            l          _,.-'\n"))
    print((r"      ,---..         |L     _.-'\n"))
    print((r"    ,'      `.      / |  ,-'\n"))
    print((r"   /          `  _,'  ;-'\n"))
    print((r" ,'--.       ,-`|  ,-'\n"))
    print((r"/     L   _,'  _|-'\n"))
    print(("(       \\-' _,-'\n"))
    print((r"`......^.-' mh\n"))
    print(("\n"))
    print(("\n"))
def pokemon3():
    print((r"      ,-.                                            ___.._\n"))
    print((r"_     `. `.                                    _,-\"\"\"      ',._\n"))
    print(("`.`.      `.\\                                _,'         _..-'  `.\n"))
    print((r" `._\\       `.                            ,'         _,'_,.-'-.  \\\n"))
    print((r"     `.       `.                        ,'        ,-',-\"       \\  .\n"))
    print((r"       `.       \\                      /  _,----\"',-'           L  L\n"))
    print((r"         `.      \\                   ,' _.--\"-.  [              |  |\n"))
    print((r"           `.     .                 / ,'       | |     _..---../   |\n"))
    print((r"             .     L               / /         | j ,.-'        `   |\n"))
    print((r"              \\    .              ' /          j ,'             |  |\n"))
    print((r"               \\    .            ' /          ' /               |  |\n"))
    print((r"                \\   l           / /          /,'                j  '\n"))
    print((r"                 L__L._        / /          +'      __,........'  j\n"))
    print((r"               ,'   '  \"`.    / /         .' _,.--'\"           \\  |\n"))
    print((r"              /,\"\"-.      `. ' '        _/.-'                  | F\n"))
    print((r"             /|   / l       . /       ,'                       | |\n"))
    print((r"            | |  /  |       ]'      ,'                         | |\n"))
    print((r"           ,._\\\"'   |       |     ,'-'\"\"\"\"\"\"\"\"\"\"\"\"\"'----.._    / |\n"))
    print((r"           |  \\`.._,'       F  _,'                         `--'  |\n"))
    print((r"           `..'           _/ ,:_____                         L   |\n"))
    print((r"             `..          .-'       `'--.._                   | j\n"))
    print((r"           _,. /,---.       \\              `--..              | |\n"))
    print((r"          F  <j-.'   `       ._                 `\"-._        j  '\n"))
    print((r"          |  <|`,.    |       `L._                   `..   _, ,'\n"))
    print((r"          `..<|`.___,'        |.  `-.                   Y\"' _.\n"))
    print((r"             `L               | `.   `-.._____________,',.-'\n"))
    print((r"               `.            .Y   \\      `\"\".\"\"\"\"\".  .\"'\n"))
    print((r"                 `.        ,' |\\   `.        `+-._ \\  |\n"))
    print((r"                   `,--. -'   | .    `.       `   `.| |\n"))
    print((r"                   /    //    |  \\    ``-..___/     | |\n"))
    print((r"                  j    .l     |   .    F   \\   `   F  |\n"))
    print((r"                  |    ||     |    `   `    .   ` ,  /\n"))
    print((r"                  |    ||    F      `-.|     . _,' _'\n"))
    print((r"                  |   / |    |       `._`-----'  ,'\n"))
    print((r"                  |  /  |   /           `-------'\n"))
    print((r"                  l /   \\_,'\n"))
    print((r"                   \" mh\n"))
def evolve():
    if pokemon_level == 10:
        global pokemon_name
        pokemon2()
        pokemon_name = "Metapod"
        print(f"Congrats, you have now evolved to {pokemon_name}, stage 2")
    if pokemon_level == 20:
        pokemon3()
        pokemon_name = "Butterfree"
        print(f"Congrats, you have now evolved to {pokemon_name}, stage 3")
def choice1():
    global pokemon_level
    pokemon_level = 0
    global day
    day = 0

    global pokemon_name
    pokemon_name = "Caterpie"

    while True:
        day = day + 1
        print(f"Day {day}")
        print(f"Welcome to Pokemon Trainer! This is {pokemon_name}!")
        action = input("Do you want to train, rest,exit, or battle: ")
        if action == "train":
            print(f"{pokemon_name} completed 25 deadbugs!")
            pokemon_level = pokemon_level + 1
            print("....")
            print(".......")
            print(".........")
            time.sleep(1)
            print(f"Level up!... Level {pokemon_level}")

            evolve()


        if action == "rest":
            print(f"{pokemon_name} ate leaves and fell asleep")
            print("....")
            print(".......")
            print(".........")
            time.sleep(1)
            print(f"{pokemon_name} is at Level {pokemon_level}")
            pokemon1()


        if action == "exit":
            print("Thanks for playing!")
            break
        if action == "battle":
            choose = input("Do you want boss battle, or friendly battle?: ")
            if choose == "boss battle":
                print("You have worked your entire life leading up to this moment, you will now meet your fate.")
                time.sleep(1.5)
                print("....")
                time.sleep(2)
                print("......")
                print("You have met Volo")
                print("Volo attacks first, dealing a lengthy amount of damage.")
                action = input("What do you do, acid downpour or bloom doom?: ")
                if action == "acid downpour":
                    print("You sucessfully dealt Volo with enough damage to weaken him.")
                    time.sleep(1)
                    print(".......")
                if action == "bloom doom":

                    print("Yikes you missed, Volo now has the upperhand")
                    time.sleep(1)
                print("After a long and lengthy battle, your fate has been decided.Has your training really paid off?")
                time.sleep(2)
                print("...")
                time.sleep(2)
                print(".......")
                if pokemon_level < 2:
                    print("You have lost, and have come to the end of the game. Thanks for playing, until we meet again. ")
                    break
                if pokemon_level > 2:


                    print("Congratulation, you have won the battle. You will now gain +2 levels")

                    pokemon_level == pokemon_level + 2
                    print(f" Level {pokemon_level + 2}")

            if choose == "friendly battle":
                print("You will battle Charmander")
                time.sleep(1.5)
                print("Be prepared to do your best")
                time.sleep(1.5)
                power = input("What attack do you do, branch poke or bug bite?: ")
                if power == "branch poke":
                    time.sleep(2)
                    print("You have poked Charmander and he retaliates dealing you damage. Not enough to take you out though.")
                    time.sleep(1)
                    print(".........")
                if power == "bug bite":
                    print("You have bitten Charmander, he breathes fire upon you. You've dodged it. ..... for now.")
                    time.sleep(2)
                if pokemon_level < 2:
                    print ("Oh no, you didn't train hard enough. You've lost, train harder next time.")
                    time.sleep(2)
                if pokemon_level > 2:
                    print("Congrats! You've won, but just because you win now doesn't mean you always will....")
#Main
pokegame()
