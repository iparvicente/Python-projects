#Ixbalanke Par V
#Creates the To-do List App that allows the user to keep track of items that must get done during the day.
#Shopping
import sys
todo = []
donelist = []

def grocery():

    while True:
        ask = input("Enter an item you must buy:  ")                                        #Gathers input from the user
        if ask.lower() == "exit":
            print("Thanks for playing")
            break
        else:
            todo.append(ask)

        print(f"To Do list: {todo}")
        print(f"Done list: {donelist}")
    #_______________________________________________________________________________________________________________________________________________________________________________________
        while todo:
            user_input = input("Enter an item you have already or bought,type exit to leave, or continue to keep entering input:  ").lower()                  #
            try:
                todo.remove(user_input)
            except:
                print("Error occurred, please try again")
                 

            if user_input == "exit":
                sys.exit()

            if user_input in todo:
                donelist.append(user_input)
                todo.remove(user_input)
                print(f"To Do list: {todo}")
                print(f"Done list: {donelist}")
            if user_input == "continue":
                break





    #_____________________________________________________________________________________________________________________________________________________________________________________
            takeoff = input("Do you want to remove anything from the To Do List (or clear completely?): ").lower()
            if takeoff == "no":
                clear = input("Do you want to remove anything from the Done List?(or clear completely?):  ").lower()
                if  clear == "no":
                    break
                if  clear in donelist:
                    donelist.remove(clear)

                    print(f"To Do list: {todo}")
                    print(f"Done list: {donelist}")
            if takeoff in todo:
                    todo.remove(takeoff)
                    print(f"To Do list: {todo}")
                    print(f"Done list: {donelist}")

    #___________________________________________________________________________________________________________________________________________________________________________________________

            else:
                sys.exit()


grocery()



















