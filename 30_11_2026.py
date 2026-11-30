contacts={}
def add_contact():
    name = input("enter contact name: ").strip()
    phone= input("enter contact number: ").strip()
    contacts[name]=phone
    print("contact add succesfully")
def view_contact():
    if not contacts:
        print("no contact found")
    else:
        print("--------contact list---------")
        for  name,phone in contacts.items():
            print(f"Name:{name}   :   Number:{phone}")
            
def search_contact():
    name= input("enter name to search: ").strip()
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:
        print("contact not found")
def delete():
    name=input("enter to delete name: ").strip()
    if name in contacts:
        del contacts[name]       
        print("contact delete succesfully")
    else:
        print("contact not found")
def main():
    while True:
        print("-----------contact book menu-----------") 
        print("1. add contact")
        print("2. view contacts")
        print("3. search contact")
        print("4. delete contact")
        print("5. exit")
        choice=input("enter the choice(1-5): ")
        if choice=="1":
            add_contact()
        elif choice=="2":
            view_contact()
        elif choice=="3":
            search_contact()
        elif choice=="4":
            delete()
        elif choice=="5":
            print("Good byy")
            break
        else:
            print("invalid choice please enter (1-5 ):  ")
                                
main()
                
                       
        