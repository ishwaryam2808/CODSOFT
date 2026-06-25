contacts = []

def add_contact(contacts):
    name = input("Enter contact name: ")
    phone = input("Enter contact phone number: ")
    email = input("Enter contact email: ")
    address = input("Enter contact address: ")
    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }
    contacts.append(contact)
    print(f"Contact {name} added successfully.")
def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return
    for index, contact in enumerate(contacts):
        print(f"Contact {index + 1}:")
        print(f"Name: {contact['name']}")
        print(f"Phone: {contact['phone']}")
        print(f"Email: {contact['email']}")
        print(f"Address: {contact['address']}")
        print()
def search_contact(contacts):
    search_name = input("Enter the name of the contact to search: ")
    found_contacts = [contact for contact in contacts if search_name.lower() in contact['name'].lower() or search_name in contact['phone']]
    if not found_contacts:
        print(f"No contacts found with the name '{search_name}'.")
        return
    for index, contact in enumerate(found_contacts):
        print(f"Contact {index + 1}:")
        print(f"Name: {contact['name']}")
        print(f"Phone: {contact['phone']}")
        print(f"Email: {contact['email']}")
        print(f"Address: {contact['address']}")
        print()
def update_contact(contacts): 
    search_name = input("Enter the name of the contact to update: ")
    found_contacts = [contact for contact in contacts if search_name.lower() in contact['name'].lower()]
    if not found_contacts:
        print(f"No contacts found with the name '{search_name}'.")
        return
    for index, contact in enumerate(found_contacts):
        print(f"Contact {index + 1}:")
        print(f"Name: {contact['name']}")
        print(f"Phone: {contact['phone']}")
        print(f"Email: {contact['email']}")
        print(f"Address: {contact['address']}")
        print()
    contact_index = int(input("Enter the contact number to update: ")) - 1
    if 0 <= contact_index < len(found_contacts):
        contact_to_update = found_contacts[contact_index]
        new_name = input(f"Enter new name (leave blank to keep '{contact_to_update['name']}'): ")
        new_phone = input(f"Enter new phone (leave blank to keep '{contact_to_update['phone']}'): ")
        new_email = input(f"Enter new email (leave blank to keep '{contact_to_update['email']}'): ")
        new_address = input(f"Enter new address (leave blank to keep '{contact_to_update['address']}'): ")
        
        if new_name:
            contact_to_update['name'] = new_name
        if new_phone:
            contact_to_update['phone'] = new_phone
        if new_email:
            contact_to_update['email'] = new_email
        if new_address:
            contact_to_update['address'] = new_address
        
        print("Contact updated successfully.")
    else:
        print("Invalid contact number.")

def delete_contact(contacts): 
    search_name = input("Enter the name of the contact to delete: ")
    found_contacts = [contact for contact in contacts if search_name.lower() in contact['name'].lower()]
    if not found_contacts:
        print(f"No contacts found with the name '{search_name}'.")
        return
    for index, contact in enumerate(found_contacts):
        print(f"Contact {index + 1}:")
        print(f"Name: {contact['name']}")
        print(f"Phone: {contact['phone']}")
        print(f"Email: {contact['email']}")
        print(f"Address: {contact['address']}")
        print()
    contact_index = int(input("Enter the contact number to delete: ")) - 1
    if 0 <= contact_index < len(found_contacts):
        contact_to_delete = found_contacts[contact_index]
        contacts.remove(contact_to_delete)
        print("Contact deleted successfully.")
    else:
        print("Invalid contact number.")
def show_menu():
    while True:
        print("Contact Book Menu:")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            add_contact(contacts)
        elif choice == '2':
            view_contacts(contacts)
        elif choice == '3':
            search_contact(contacts)
        elif choice == '4':
            update_contact(contacts)
        elif choice == '5':
            delete_contact(contacts)
        elif choice == '6':
            print("Exiting the contact book. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
contact_book = show_menu()
