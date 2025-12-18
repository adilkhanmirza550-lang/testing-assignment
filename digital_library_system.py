class Book: 
    def __init__(self, title, author, book_id, copies):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.total_copies = copies
        self.available_copies = copies 
        
    def __str__(self):
        return f"ID: {self.book_id} | {self.title} by {self.author} | Available: {self.available_copies}/{self.total_copies}"

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author, book_id, copies):
        # 'Book' class ko sahi tarah call kiya
        new_book = Book(title, author, book_id, copies)
        self.books.append(new_book)
        print("Book successfully added")

    def view_books(self):
        if not self.books:
           print("No books available")
        else:
            for book in self.books:
                print(book)

    def search_by_title(self, title):
        found = False
        for book in self.books:
            if title.lower() in book.title.lower():
                print(book)
                found = True
        if not found:
            print("❌ Book not found")

    
    def search_by_author(self, author):
        found = False
        for book in self.books:
            if author.lower() in book.author.lower():
                print(book)
                found = True
        if not found:
            print("Author not found")

    def borrow_book(self, book_id, user_name):
         for book in self.books:
             if book.book_id == book_id:
                 if book.available_copies > 0:
                     book.available_copies -= 1 
                     print(f" {user_name} ne book borrow karli")
                 else:
                     print("Books available nahi hain")
                 return
         print("Book ID galat hain!")        

    def return_book(self, book_id):
         for book in self.books:
             if book.book_id == book_id:
                 if book.available_copies < book.total_copies:
                     book.available_copies += 1 
                     print("Book return ho gayi")
                 else:
                     print(" All copies already in library")
                 return
         
         print("Book ID galat hai!")    


library = Library()

while True:
    print("\n Welcome to Digital Library System")
    print("1. Add Book")
    print("2. Search by Title")
    print("3. Search by Author")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. View All Books")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter title: ")
        author = input("Enter author: ")
        book_id = input("Enter book ID: ")
        copies = int(input("Enter total copies: "))
        library.add_book(title, author, book_id, copies)

    elif choice == "2":
        title = input("Enter title to search: ")
        library.search_by_title(title)

    elif choice == "3":
        author = input("Enter author name: ")
        library.search_by_author(author) # Ab ye error nahi dega

    elif choice == "4":
        book_id = input("Enter book ID: ")
        user = input("Enter your name: ")
        library.borrow_book(book_id, user)

    elif choice == "5":
        book_id = input("Enter book ID: ")
        library.return_book(book_id)

    elif choice == "6":
        library.view_books()

    elif choice == "7":
        print("Thanks for using Library System")
        break
    else:
        print(" Invalid choice, try again")