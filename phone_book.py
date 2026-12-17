phonebook = {} # dictionary

def add_entry():   
    name = input("Enter a name: ")
    number = input("Enter a phone number: ")
    
    phonebook[name] = number
    print("\nEntry added successfully.")

def search_entry():
    name = input("Enter a name to search for: ")
    
    if name in phonebook:
        print(f"\n{name}'s phone number is: {phonebook[name]}")
    else:
        print(f"\n'{name}' is not in the phonebook.")
def modify_entry():
    pass



def delete_entry():
    name = input("Enter a name to delete: ")
    
    if name in phonebook:
        del phonebook[name]
        print(f"\nEntry for '{name}' deleted successfully.")
    else:
        print(f"\n'{name}' is not in the phonebook.")

def display_phonebook():
    if phonebook:
        print("\nPhonebook:")
        for name, number in phonebook.items():
            print(f"{name}: {number}")
    else:
        print("\nThe phonebook is empty.")


while True:
    print("-----Ahmad Bola Tinubu Academy Phonebook-----")
    print("----------------------------------------------")
    print("PRESS [1] to Add a number ")
    print("PRESS [2] to Search a number ")
    print("PRESS [3] to Modify a number ")
    print("PRESS [4] to Delete a number ")
    print("PRESS [5] to Display all numbers")
    print("PRESS [0] to Exit Program: ")

    choice = int(input("Enter Your Choice [0 - 5]: "))

    if choice == 1:
        add_entry()
    elif choice == 2:
        search_entry()
    elif choice == 3:
        modify_entry()
    elif choice == 4:
        delete_entry()
    elif choice == 5:
        display_phonebook()
    elif choice == 0:
        break
    else:
        print("Invalid choice! choose from 0 - 5")
