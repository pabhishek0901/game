import json

def contact_load():
    if os.path.exists("contacts.json"):
     with open("contacts.json","r") as f:
          return json.load(f)
    return {}
     
def save_contact(contact):
    with open("contacts.json","w") as f:
         json.dump(contact,f,indent=4)

def details(n,contact):
    if n==1:
        name=input("enter name to add : ")
        number=input("enter number: ")
        email=input("enter email: ")
        contact[name]=({"phone":number,"email":email})

    elif n==2:
        name=input("enter name to delete: ")
        if name not in contact:
             print("not there")
        else:
            del contact[name]

    elif n==3:
        name=input("enter name to search : ")
        if name in contact:
              print(name,contact[name])
        else:
             print("not there")

    elif n==4:
        name=input("enter name to update : ")
        number=int(input("enter number: "))
        email=input("enter email: ")
        contact[name]={"phone":number,"email":email}

    elif n==5:
        for i,j in contact.items():
            print(f"{i}: {j}")
    return contact
contact=contact_load()
while True:
    print("\nContact Book")
    print("1. Add Contact")
    print("2. Delete Contact")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. List All Contacts")
    print("6. Exit")
    n=int(input("choice from 1 to 6 : "))
    if n==6:
            save_contact(contact)
            break
    contact=details(n,contact)
    save_contact(contact)