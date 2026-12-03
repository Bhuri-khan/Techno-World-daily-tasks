from Liberary_management_system.Books.return_book import Return
from Liberary_management_system.Books.issue_book import Issue



import json
import uuid
import datetime
class Books:
    def add_book(self):
        with open("Liberary_management_system/database/book.json","r") as file:
            data=json.load(file)
           
            book_id = str(uuid.uuid4())[:4]
            while True:
                book_name = input("Enter book name: ")
                if len(book_name)>10:
                    if book_name.isalpha():
                        break
                    else:
                        with open("Liberary_management_system/logs/error.log","a") as file:
                            file.write(f"[str{datetime.datetime.now()}][ERROR]-book_name - only alpha value")
                        print("only alpha value book name")
                else:
                    with open("Liberary_management_system/logs/error.log","a")as file:
                        file.write(f"[str{datetime.datetime.now()}][ERROR]- book name - invalid book name: ")
                    print("invalid book name ")   
            while True:        
                price = input("Enter price: ")
                if len(price)>0:
                    if price.isdigit():
                        break
                    else:
                        with open("Liberary_management_system/logs/error.log","a")as file:
                            file.write(f"[str{datetime.datetime.now()}][ERROR]-price - only number ")
                        print("only number value")   
                else:
                    with open("Liberary_management_system/logs/error.log","a")as file:
                        file.write(f"[str{datetime.datetime.now()}][ERROR]-price - only number ")
                    print("only number value")  
            while True:
                quantity = input("Enter quantity: ")
                if len(quantity)>0:
                    if quantity.isdigit():
                        break
                    else:
                        with open("Liberary_management_system/logs/error.log","a")as file:
                            file.write(f"[str{datetime.datetime.now()}][ERROR]-quantity-only didgit \n")
                        print("invalid quantity")    
                        
                else:
                    with open("Liberary_management_system/logs/error.log","a")as file:
                        file.write(f"[str{datetime.datetime.now} [ERROR] - quantity - invalid value\n")
                    print("invalid quantity ")        
                        
            
            book = {
                "book_id": book_id,
                "book_name": book_name,
                "price": price,
                "quantity": quantity,
                "available_quantity": quantity,
                "added_date": str(datetime.date.today())
            }

        data.append(book)
        with open("Liberary_management_system/database/book.json", "w") as file:
            json.dump(data, file, indent=4)
            print("Book added successfully!")
            
    def view_book(self):
        with open("Liberary_management_system/database/book.json","r") as file:
            data=json.load(file)
            count=0
           
            print("============================================================================")
            print("*                          LIBERARY BOOK                                   *")
            print("============================================================================")
            print("S.NO   BOOK ID     BOOK NAME    PRICE     QUANTITY     AVAILABLE QUANTITY   ")
            
            for i in data:

                count += 1

                print(
                    str(count).ljust(8),
                    i["book_id"].ljust(10),
                    i["book_name"].ljust(10),
                    str(i["price"]).ljust(16),
                    str(i["quantity"]).ljust(21),
                    str(i["available_quantity"])
                    )
    def search_book(self):
        with open("Liberary_management_system/database/book.json")as file:
            data=json.load(file)
            
            
  
            book_name = input("please enter the book_name:") 
            for i in data:
                if i["book_name"].lower() == book_name.lower():
                    print("Book_id: ",i ["book_id"])
                    print("Book_Name: ",i["book_name"])
                    print("price: ",i["price"])
                    print("Quantity:" ,i["quantity"])
                    print("Available_quantity: ",i["quantity"])
                    return
                else:        
    
                    print("data is not found")
                    break
            else:
                with open("Liberary_management_system/log/error.log","a") as file:
                    file.write(f"[str{datetime.datetime.now()}][ERROR] - add data ")
                print("please enter the add data student:")  
            
  
  
    def book_update(self):
        
        with open("Liberary_management_system/database/book.json",'r') as file:
            data=json.load(file)
        while True:
            print("1. Book Name Update") 
            print("2. price update")
            print("3. quantity update")
            print("4. available_quantity update")  
            print("5. exit ") 
            choice=input("Enter Your Choice: ")
            if choice=="1":
                old_book_name=input("Enter Old Book Name: ")
                for i in data:
                    if i["book_name"]==old_book_name:
                        new_book_name=input("Enter Your New Book Name: ")
                        i["name"]=new_book_name
                        with open("Liberary_management_system/database/book.json",'w') as file:
                            json.dump(data,file,indent=4)
                        print(" Book Name Update Successful")
                        break
                            
            elif choice=="2":
                old_price=input("Enter Old Price Name: ")
                for i in data:
                    if i["price"]==old_price:
                        new_price=input("Enter Your New Price: ")
                        i["price"]=new_price
                        with open("Liberary_management_system/database/book.json",'w') as file:
                            json.dump(data,file,indent=4)
                        print("price Update Successful")
                        break
            elif choice=="3":
                old_quantity=input("Enter Old Quantity : ")
                for i in data:
                    if i["quantity"]==old_quantity:
                        new_quantity=input("Enter New Quantity : ")
                        i["quantity"]=new_quantity
                        with open("Liberary_management_system/database/book.json",'w') as file:
                            json.dump(data,file,indent=4)
                        print("Quantity Update Successful")
                        break
            elif choice=="4":
                old_available_quantity=input("Enter Old Available Quantity: ")
                for i in data:
                    if i["available_quantity"]==old_available_quantity:
                        new_available_quantity=input("Enter New Available Quantity : ")
                        i["available"]=new_available_quantity
                        with open("Liberary_management_system/database/book.json",'w') as file:
                            json.dump(data,file,indent=4)
                        print("Available Quantity Update Successful")
                        break        
            elif choice=="5":
                print("Exit Successful")
                break
    def delete(self):

        with open("Liberary_management_system/database/book.json", "r") as file:
            data = json.load(file)

            book_name = input("Please enter the book_name to delete: ")

            for i in data:
                if i["book"].lower() == book_name.lower():
                    data.remove(i)

                with open("Liberary_management_system/database/book.json", "w") as file:
                    json.dump(data, file, indent=4)

                    print("book detail deleted successfully!")
                    return
            else:
                with open("Liberary_management_system/logs/error.log","a") as file:
                    file.write(f"[str{datetime.datetime.now()}][ERROR] - invalid book ")
                print("data is not found ")
def book_men(self):
    while True:
        print("=================================")
        print("*     BOOK MANAGEMENT           *")
        print("=================================")
        print("1. add book")
        print("2. view book")
        print("3. search book")
        print("4. update book")
        print("5. issue book")
        print("6. Return book")
        print("7. delete book")
        print("8. back")
        choice = input("enter the choice ")
        if choice =="1":
            obj=Books()
            obj.add_book()
        elif choice =="2":
            obj=Books()
            obj.view_book()
        elif choice =="3":
            obj=Books()
            obj.search_book()
        elif choice=="4":
            obj=Books
            obj.book_update()
        elif choice=="5":
            obj=Issue()
            obj.issue_book()
        elif choice=="6":
            obj=Return()
            obj.return_book()
        elif choice=="7":
            obj=Books()
            obj.delete()
        elif choice =="8":
            print("yes")
        else:
            print("invalid choice ")                                                                                                                                                                                                                                                        