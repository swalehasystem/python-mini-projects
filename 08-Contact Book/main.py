contacts=[]
while True:
    print("========MENU=======")
    print("1.Add a contact")
    print("2.View all contacts")
    print("3.Search for a contact")
    print("4.Update a contact")
    print("5.Delete a contact")
    print("6.Exit")
    try:
        option=int(input("Choose an option:"))
        if option==6:
            print("Exiting Contact Book....")
            break
        elif option==1:
            name=input("Enter a name:")
            phone=input("Enter a phone number:")
            email=input("Enter an email:")
            contact={
                "name":name,
                "phone":phone,
                "email":email
            }
            contacts.append(contact)
            print("Contact Added Successfully!")
        elif option==2:
            if len(contacts)==0:
                print("Contact Book is empty.")
            else:
                for contact in contacts:
                    print(f"{contact['name']}  -{contact['phone']}  -{contact['email']} ")
        elif option==3:
            search=input("Seach a contact by a name:")
            found=False
            for contact in contacts:
                if contact["name"].lower()==search.lower():
                    print(f"{contact['name']}  -{contact['phone']}  -{contact['email']} ")
                    found=True
                    break
            if not found:
                print("Contact not found.")
        elif option==4:
            search=input("Enter a contact name to update:")
            found=False
            for contact in contacts:
                if contact["name"].lower()==search.lower():
                    new_phone=input("Enter a new phone number")
                    new_email=input("Enter a new email:")
                    contact["phone"]=new_phone
                    contact["email"]=new_email
                    found=True
                    print("Contact Updated Successfully!")
                    break
            if not found:
                print("Contact not found.")
        elif option==5:
            search=input("Seach a contact by a name:")
            found=False
            for i,contact in enumerate(contacts,start=0):
                if contact["name"].lower()==search.lower():
                    contacts.remove(contact)
                    found=True
                    print("Contact deleted successfullyy!")
                    break
            if not found:
                print("Contact not found.")
        else:
            print("Invalid Input!")
    except ValueError:
        print("Invalid Input! Please enter a vlaid number")
