#Design a command-line application to store and manage contacts. Users should be able to add, view, and delete contacts.
# #This will help you practice working with data structures like lists or dictionaries.

# TODO: Create an empty dictionary to hold all contacts.
#   - Key: the contact's name   
#   - Value: their details (a phone number, or a nested dictionary with phone, email, etc.)


def add_contact():
    # 1. Ask the user for the contact's name and strip extra spaces.
    # 2. If the name is blank, print a message and stop (return early).
    # 3. Decide on case: should "aiden" and "Aiden" be the same contact?
    #    If so, change the name to one case before using it as a key.
    # 4. If the name is already in the dictionary, warn the user and stop
    #    (or ask whether they want to overwrite it).
    # 5. Ask for the details (phone number, email, ...) and strip them too.
    # 6. Store the details in the dictionary under the name.
    # 7. Print a success message (only once it has actually been saved).
    pass


def view_contacts():
    # 1. If the dictionary is empty, print "No contacts yet" and stop.
    # 2. Otherwise loop through the dictionary's names and details.
    # 3. Print each contact on its own line in a readable format,
    #    e.g. "Name: ... | Phone: ...", not the raw dictionary.
    pass


def view_one_contact():
    # (Optional)
    # 1. Ask for the name to look up, then strip it and adjust its case the same way as in add_contact.
    # 2. If the name is in the dictionary, print its details.
    # 3. Otherwise print "Contact not found".
    pass


def delete_contact():
    # 1. Ask for the name to delete, then strip it and adjust its case the same way as in add_contact.
    # 2. If the name is in the dictionary, remove it and print a success message.
    # 3. Otherwise print "Contact not found" (no success message!).
    pass


def main():
    # 1. Start a loop that keeps running until the user chooses to quit.
    # 2. Inside the loop, print the menu, e.g.:
    #       1. Add contact
    #       2. View all contacts
    #       3. View one contact
    #       4. Delete contact
    #       5. Quit
    # 3. Read the user's choice with input() and strip it.
    #    Remember: compare it to strings like "1", not numbers like 1.
    # 4. Call the matching function for each choice.
    # 5. For Quit: print a goodbye message and break out of the loop.
    # 6. Add a final else for invalid choices ("Invalid option, try again").
    pass


# Stretch goals (once everything above works):
#   - edit_contact(): update an existing contact's details.
#   - search_contacts(): find contacts whose name contains what the user typed.
#   - save_contacts() / load_contacts(): use the json module to write the
#     dictionary to a file on quit and read it back when the program starts.


main()
