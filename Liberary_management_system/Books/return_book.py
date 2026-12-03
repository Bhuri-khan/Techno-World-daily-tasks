
import json
import datetime
class Return:
    def return_book(self):

        with open("Liberary_management_system/database/book.json", "r") as file:
            books = json.load(file)

        book_id = input("Enter Book ID: ")

        found = False

        for book in books:

            if book["book_id"] == book_id:

                book["available_quantity"] += 1

                found = True

                print("Book Returned Successfully!")
                print("Book Name:", book["book_name"])
                print("Available Quantity:", book["available_quantity"])

                break
            if found == False:
                print("Book Not Found!")

        with open("Liberary_management_system/database/return_book.json", "w") as file:
            json.dump(books, file, indent=4)

