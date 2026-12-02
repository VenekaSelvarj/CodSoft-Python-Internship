
contacts = []

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    print("Contact added successfully!")

def view_contacts():
    if not contacts:
        print("No contacts found!")
    else:
        print("\n--- CONTACT LIST ---")
        for i, contact in enumerate(contacts, start=1):
            print(f"\nContact {i}")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print("Address:", contact["address"])

def search_contact():
    search = input("Enter name or phone number: ").lower()

    found = False
    for contact in contacts:
        if (search in contact["name"].lower()
                or search in contact["phone"]):
            print("\nContact Found!")
            print(contact)
            found = True

    if not found:
        print("Contact not found!")

def update_contact():
    name = input("Enter contact name to update: ").lower()

    for contact in contacts:
        if contact["name"].lower() == name:
            contact["name"] = input("New name: ")
            contact["phone"] = input("New phone: ")
            contact["email"] = input("New email: ")
            contact["address"] = input("New address: ")
            print("Contact updated successfully!")
            return

    print("Contact not found!")

def delete_contact():
    name = input("Enter contact name to delete: ").lower()

    for contact in contacts:
        if contact["name"].lower() == name:
            contacts.remove(contact)
            print("Contact deleted successfully!")
            return

    print("Contact not found!")

while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        update_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        print("Thank you for using Contact Book!")
        break
    else:
        print("Invalid choice! Try again.")
