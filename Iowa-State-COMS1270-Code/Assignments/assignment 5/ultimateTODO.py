# Ceylin Telli            07-26-2025
# Assignment #5
#
# This program creates "The Ultimate TODO List" application.
# It allows users to add, move, delete, and save tasks into
# categories like backlog, todo, in_progress, in_review, and done.


import sys
import pickle

def printTitleMaterial():
    """Prints the title material for the game, including the student's name, class, and section number.
    """
    print("The Ultimate TODO List!")
    print()

    # Student name and section
    print("By: Ceylin Telli")
    print("[COM S 127 - Section 1]")
    print()


def initList():
    """Create a Dictionary of Lists – this is the primary data structure for the script.

    :return Dictionary of Lists: A dictionary whose keys contain the various categories the user can access.
                                 The values are lists the user can modify.
    """
    todoList = {}
    todoList["backlog"] = []
    todoList["todo"] = []
    todoList["in_progress"] = []
    todoList["in_review"] = []
    todoList["done"] = []

    return todoList



def checkIfListEmpty(todoList):
    """This function checks if there are any entries in the Dictionary of Lists data structure.

    :param Dictionary of Lists todoList: A dictionary whose keys contain the various categories the user can access.
    :return Boolean: If there is at least one item in the data structure, return False – it is not empty. Otherwise, return True.
    """
    if (len(todoList["backlog"]) > 0 or
        len(todoList["todo"]) > 0 or
        len(todoList["in_progress"]) > 0 or
        len(todoList["in_review"]) > 0 or
        len(todoList["done"]) > 0):
        return False
    return True


def saveList(todoList):
    """Allows the user to save their data to a binary file.

    :param Dictionary of Lists todoList: A dictionary whose keys contain the various categories the user can access. The values are lists the user can modify.
    """
    try:
        listName = input("Enter List Name (Exclude .lst Extension): ")
        with open("./" + listName + ".lst", "wb") as pickle_file:
            pickle.dump(todoList, pickle_file)
    except:
        print("ERROR (saveList): ./{0}.lst is not a valid file name!".format(listName))
        sys.exit()

def loadList():
    """Allows the user to load their data from a binary file.

    :return Dictionary of Lists: A dictionary whose keys contain the various categories the user can access. The values are lists the user can modify.
    """
    try:
        listName = input("Enter List Name (Exclude .lst Extension): ")
        with open("./" + listName + ".lst", "rb") as pickle_file:
            todoList = pickle.load(pickle_file)
    except:
        print("ERROR (loadList): ./{0}.lst was not found!".format(listName))
        sys.exit()
    
    return todoList

def checkItem(item, todoList):
    """This function iterates through all the keys in the dictionary, and checks each list to see if a key is present.

    :param String item: The string to search for in each list.
    :param Dictionary of Lists todoList: A dictionary whose keys contain the various categories the user can access.
    :return Boolean, String, Integer: True/False if found, the key name, and the index in the list.
    """
    itemFound = False
    keyName = ""
    index = -1

    for key in todoList:
        if item in todoList[key]:
            itemFound = True
            keyName = key
            index = todoList[key].index(item)
            break

    return itemFound, keyName, index

    

def addItem(item, toList, todoList):
    """This function allows the user to add an item to a specific list in the todoList data structure.

    :param String item: The String to search for in each list.
    :param String toList: The key in the dictionary whose list to add the item to.
    :param Dictionary of Lists todoList: A dictionary whose keys contain the various categories the user can access.
    :return Dictionary of Lists: The updated todoList.
    """
    # Check if the item is already in any list
    itemFound, keyName, index = checkItem(item, todoList)

    if not itemFound:
        todoList[toList].append(item)
        print(f"'{item}' has been added to '{toList}'.")
    else:
        print(f"ERROR: '{item}' already exists in '{keyName}' at position {index}.")

    return todoList


def deleteItem(item, todoList):
    """This function allows the user to delete an item in the todoList data structure.

    :param String item: The String to search for in each list.
    :param Dictionary of Lists todoList: A dictionary whose keys contain the various categories the user can access.
    :return Boolean, Dictionary of Lists: True/False depending on whether the item was found, and the modified todoList.
    """
    # Check if the item exists in any of the lists
    itemFound, keyName, index = checkItem(item, todoList)

    if itemFound:
        todoList[keyName].pop(index)
        print(f"'{item}' has been removed from '{keyName}'.")
    else:
        print(f"ERROR: '{item}' does not exist in any list.")

    return itemFound, todoList


def moveItem(item, toList, todoList):
    """This function allows the user to move an item from one list in the Dictionary of Lists to another.

    :param String item: The item to move.
    :param String toList: The key in the dictionary whose list to add the item to.
    :param Dictionary of Lists todoList: A dictionary whose keys contain the various categories the user can access.
    :return Dictionary of Lists: The updated todoList.
    """
    # First, try to delete the item from its current list
    itemFound, todoList = deleteItem(item, todoList)

    # If it was found and deleted, add it to the new list
    if itemFound:
        todoList = addItem(item, toList, todoList)
        print(f"'{item}' has been moved to '{toList}'.")
    else:
        print(f"ERROR: '{item}' could not be moved because it was not found.")

    return todoList


def printTODOList(todoList):
    """This function prints out the contents of the Dictionary of Lists data structure.

    :param Dictionary of Lists todoList: A dictionary whose keys contain the various categories the user can access.
    :return None: After printing out the contents of the Dictionary of Lists data structure, we are explicitly returning 'None.'
    """
    # Loop through all keys and print the key with its list
    for key in todoList:
        print(f"{key}: {todoList[key]}")
    print()  # Add a blank line for readability

    return None


def runApplication(todoList):
    """This function provides the primary functionality for the application. It allows the user to add items to the data structure, move items,
    delete items, save the data structure to a binary file, and return to the main menu.

    :param Dictionary of Lists todoList: A dictionary whose keys contain the various categories the user can access. The values are lists the user can modify.
    :return Dictionary of Lists: This function returns the modified Dictionary of Lists data structure.
    """
    while True:
        print("-----------------------------------------------------------------")
        choice = input("APPLICATION MENU: [a]dd to backlog, [m]ove item, [d]elete item, [s]ave list, or [q]uit to main menu?: ")
        print()

        if choice == "a":
            item = input("Enter an item: ")
            todoList = addItem(item, "backlog", todoList)
            printTODOList(todoList)

        elif choice == "m":
            if not checkIfListEmpty(todoList):
                item = input("Enter the item you want to move: ")

                # Ensure item exists
                itemFound, _, _ = checkItem(item, todoList)
                while not itemFound:
                    print(f"ERROR: '{item}' does not exist. Try again.")
                    item = input("Enter the item you want to move: ")
                    itemFound, _, _ = checkItem(item, todoList)

                # Ask for target list
                toList = input("Enter the target list (backlog/todo/in_progress/in_review/done): ")
                while toList not in todoList:
                    print("ERROR: Invalid list name. Try again.")
                    toList = input("Enter the target list (backlog/todo/in_progress/in_review/done): ")

                todoList = moveItem(item, toList, todoList)
            else:
                print("No items to move!")

            printTODOList(todoList)

        elif choice == "d":
            if not checkIfListEmpty(todoList):
                item = input("Enter the item you want to delete: ")

                # Ensure the item exists before trying to delete
                itemFound, todoList = deleteItem(item, todoList)
                while not itemFound:
                    print(f"ERROR: '{item}' does not exist. Try again.")
                    item = input("Enter the item you want to delete: ")
                    itemFound, todoList = deleteItem(item, todoList)

                printTODOList(todoList)
            else:
                print("No items to delete!")

        elif choice == "s":
            saveList(todoList)
            print("Saving List...")
            print()
            printTODOList(todoList)

        elif choice == "q":
            print("Returning to MAIN MENU...")
            print()
            break  # Exit the while loop

        else:
            print("ERROR: Please enter [a], [m], [d], [s], or [q].")
            print()

    return todoList


def main():
    """This is the main() function for the program. It contains all of the initial choices the user can make. These choices include:
    - Starting a new Dictionary of Lists.
    - Loading a previously saved Dictionary of Lists.
    - Quitting the script altogether.
    """
    taskOver = False
    printTitleMaterial()
    print()

    while taskOver == False:
        print("---------------------------------------------------------------")
        choice = input("MAIN MENU: [n]ew list, [l]oad list, or [q]uit?: ")
        print()

        if choice == "n":
            todoList = initList()
            printTODOList(todoList)
            runApplication(todoList)

        elif choice == "l":
            todoList = loadList()
            printTODOList(todoList)
            runApplication(todoList)

        elif choice == "q":
            taskOver = True
            print("Goodbye!")
            print()

        else:
            print("Please enter [n], [l], or [q]...")
            print()

if __name__ == "__main__":
    main()
