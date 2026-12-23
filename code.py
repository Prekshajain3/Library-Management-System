#LIBRARY MANAGEMENT SYSTEM

library=[]

def add_books():
    book=input("Enter a book name to be added: ")
    library.append(book)
    print(f"'{book}' has been added")

def issue_book():
    book=input("Enter book name to be issued: ")
    if book in library:
        library.remove(book)
        print(f"'{book}' has been issued")
    else:
        print("Book not found")

def return_book():
    book=input("Enter book name to be returned: ")
    library.append(book)
    print(f"'{book}' has been returned")

def view_books():
    if not library:
        print("No books are present in library")
    else:
        print("list of books")
        idx=1
        for book in library:
            print(f"{idx}. {book}")
            idx +=1

        print()

while(True):
    print("-------Library Management System-------")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. View Book")
    print("5. Exit")

    choice=int(input("Enter your choice:"))

    if choice==1:
        add_books()
    
    elif choice==2:
        issue_book()

    elif choice==3:
        return_book()
    
    elif choice==4:
        view_books()

    elif choice==5:
        print("Thankyou you are now exiting libarary management system")
        break

    else:
        print("Invalid choice")


