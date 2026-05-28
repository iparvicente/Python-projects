 #Artworks
#This program allows the user to filter through and search for Tate Museum Artworks and artists based off of their selections

#Initialization
import pandas as pd
import webbrowser                                     #Imported libraries to use within the code.
import sys
data = pd.read_csv("tate.csv")
title = data["Artwork Title"].tolist()
artid = data["Artist ID"].tolist()
last = data["Artist Last Name"].tolist()
first = data["Artist First Name"].tolist()
id = data["Artist ID"].tolist()
med = data["Medium"].tolist()                        #This part of the code creates lists from the data set (tate.csv) and stores them in variables so that they become callable.
year = data["Year Created"].tolist()
purchase= data["Acquisition"].tolist()
buyyear = data["Acquisition Year"].tolist()
image = data["Webpage"].tolist()
new = []                                             #This is the array used to store the various functions' information, it is cleared every time.

#Functions/lists
def artist_name(name):
    for i in range(len(last)):
        if name.upper() in last[i].upper():          #This function filters out artists by last name (last) rather than first due to repetition, then prints their artworks.
            new.append(title[i])
    if new == []:
        print("Invalid input please try again!")
    print("Here is a list of " + name + "'s artwork!")
    print(" ")
    print(new)
    print(" ")
    new.clear()


def time_frame_search(year1, year2):
    for i in range(len(year)):
        if year[i] >= year1 and year[i] <= year2:
            new.append(title[i])
    if new == []:
        print("Sorry there are no art pieces within your selected time frame.")
    print("This is artwork from the selected time frame: ")
    print(" ")
    print(new)                                        #This function filters artwork by the users selected time frame (year), then prints art pieces created within that time frame.
    print(" ")
    new.clear()


def open_art(title_word):
    for i in range(len(title)):
        if title_word.upper() in title[i].upper():
            webbrowser.open(image[i])
            new.append(purchase[i])
    if new == []:
        print("Invalid input please try again!")
    print("Here are the details of acquisitions from any artwork with " + title_word + " in the title!")
    print(" ")
    print(new)                                        #This function filters the titles of artworks (name), users enter either a word or the whole title and receive acquisition information.
    print(" ")
    new.clear()

def medium_search(medium):
    for i in range(len(med)):
        if medium.upper() in med[i].upper():
            new.append(title[i])
    if new == []:
        print("Invalid input please try again!")
    print("Here any artwork made using " + medium + " as the medium:")
    print(" ")
    print(new)                                        #This function filters through the medium array (med), users enter the name of a medium and receive artwork made in it.
    print(" ")
    new.clear()


def tate_museum():
    print("** Welcome to the Tate Museum! This a virtual menu that allows viewers like you to explore the world of art! **")     #Introduces the program to the user.
    print("** You will have the opportunity to search for different pieces of art using your selections! 👩‍🎨 Have fun! **")

    while True:
        ask = input("Would you like to search by (last name, time frame, medium, or art name)? Or would you like some useful tips about the art world first? (tips) (enter exit to quit): ").upper()
        if ask == "TIPS" or ask == "TIP":                                                    #Gives the user options to search with any parameter.
            print("- Popular artists: Richard Smith, Julian Trevelyan, Robert Mapplethorpe")
            print("- Popular art pieces: Ophelia, Gardeners, A Disciple")
            print("- Iconic years: 1913, 1917, 1925")
            print("- Popular mediums: Oil paint, Watercolour, Bronze")                        #Helps the user retain background knowledge about the museum and its art
            continue
        if ask == "LAST NAME":
            name2 = input("-Enter last name-: ")
            artist_name(name2)                                                              #Filters through data by last name, using user input as the parameter.
            continue
        if ask == "TIME FRAME":
            new_year1 = int(input("-Enter your 1st year of choice-: "))
            new_year2 = int(input("-Enter your 2nd year of choice-: "))
            time_frame_search(new_year1, new_year2)                                         #Filters through data by time frame, using user input as the parameter.
            continue
        elif ask == "MEDIUM":
            new_medium = input("-What medium would you like to search for?-: ")
            medium_search(new_medium)
        elif ask == "ART NAME":
            print("You will be asked to open the image of the art work. ** WARNING: There may be several **")
            titles_words = input("-Enter the name or a word of the title!-: ")
            open_art(titles_words)                                                          #Filters through data by title or words within the title, using user input as the parameter.
        elif ask == "EXIT":
            print("-Thank you for using this menu! Bye!-")
            sys.exit()                                                                      #This allows the user to exit the program.
        else:
            print("-Invalid input please try again!-")                                        #Ensures the user knows their input is invalid.
            continue


#Main
tate_museum()                                                                               #This calls the main function and allows the user to use the menu.


#Sources of information:
#Tate Museum
#Location: London
#The Tate Museum is a highly recognized British art museum on Millbank in Winchester. There are displays ranging from 1500 to present day.
#It opened in 1897, with a chronological layout that allows viewers to become completely immersed in the art.
#The information in this code was derived from the Tate Museum website
#URL:https://www.tate.org.uk/
#Web name: Tate
