
import json
import datetime

class Issue:

    def issue_book(self):
        with open("Liberary_management_system/database/book.json", "r") as file:
            books = json.load(file)

        book_id = input("Enter Book ID: ")
        found = False
        for book in books:
            if book["book_id"] == book_id:
                found = True

                if book["available_quantity"] > 0:
                    book["available_quantity"] -= 1
                    print("Book Issued Successfully!")

                    with open("Liberary_management_system/database/issue_book.json", "r") as file:
                        issued_books = json.load(file)

                    issued_books.append({
                        "book_id": book["book_id"],
                        "book_name": book["book_name"],
                        "issue_date": str(datetime.date.today())
                    })

                    with open("Liberary_management_system/database/issue_book.json", "w") as file:
                        json.dump(issued_books, file, indent=4)

                else:
                    print("Book Out of Stock!")

                break

        if not found:
            print("Book Not Found!")

            with open("Liberary_management_system/database/book.json", "w") as file:
                json.dump(books, file, indent=4)
            return
        with open("Liberary_management_system/database/book.json", "w") as file:
            json.dump(books, file, indent=4)


