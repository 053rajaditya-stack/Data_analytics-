FILE_NAME = "contacts.txt"

def add_contacts():
    name = input("enter name: ").strip()
    if name == "":
        print("Name cannot be empty.")
        return
    
    phone = input("Enter phone number:").strip()
    if len(phone) != 10 or not phone.isdigit():
        print ("Invalid phone number! Enter exactly 10 digits.")
        return
    
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                saved_name,saved_phone =line.strip().split(",",1)
                if saved_name.lower() == name.lower():
                    print("This contact name already exists.")
                    return
    except FileNotFoundError:
        pass
    with open(FILE_NAME,"a") as file:
        file.write(name + "," + phone + "\n")
    print("Contact Saved Successfully!")

def view_contacts():
    try:
        with open(FILE_NAME,"r")as file:
            contacts = file.readlines()
        if len(contacts) == 0:
            print("No contacts sved yet.")
            return
        print("\n----- Saved contacts -----")
        for number, line in enumerate(contacts,start=1):
            name,phone = line.strip().split(",",1)
            print(number, ".", name, "-",phone)
    except FileNotFoundError:
        print("No contacts saved yet.")           

def search_contact():
    search_name = input("Enter the name to search:").strip()
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                name,phone = line.strip().split(",",1)
                if name.lower() == search_name.lower():
                    print("contact found!")
                    print("Name:",name)
                    print("Phone",phone)
                    return
        print("Contact not found.")
        
    except FileNotFoundError:
        print("Contact not found.")   
        
def delete_contact():
    delete_name = input("Enter the name to delete:").strip()
    try:
        with open(FILE_NAME,"r") as file:
            contacts = file.readlines()
        updated_contacts = []
        deleted = False 
        
        for line in contacts:
            name,phone = line.strip().split(",",1)
            if name.lower() == delete_name.lower() and not deleted:   
                deleted = True
            else:
                updated_contacts.append(line)
                
        with open(FILE_NAME,"w") as file:
            file.writelines(updated_contacts)
        
        if deleted:
            print("Contact deleted successfully!")
        else:
            print("Contact not found.")
    except FileNotFoundError:
        print("No contacts saved yet.")
        
def main():
    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add contact")
        print("2. View all contact")
        print("3. Search contact")
        print("4. Delete contact")                                                  
        print("5. Exit")
        
        choice = input("Enter your choice.").strip()
        if choice == "1":
            add_contacts()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print("Thank you for using Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number from 1 to 5.")
            
if __name__ == "__main__":
    main()
                

                               