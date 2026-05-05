import json

class Book:
    def __init__(self, book_id, title, author, quantity):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.quantity = quantity

    def view_book_info(self):
        print(f"Book_ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Quantity: {self.quantity}")
        
    def check_availability(self):
        return self.quantity > 0

    def update_quantity(self, quantity):
        self.quantity += quantity    


class User:
    def __init__(self, user_id, name, borrowed_books = None):
        self.user_id = user_id
        self.name = name
        if borrowed_books == None:
            self.borrowed_books = []    
        else: self.borrowed_books = borrowed_books    

    def borrow_book(self, book):
        if book.check_availability():
            self.borrowed_books.append(book)
            book.update_quantity(-1)
            print(f"{self.name} borrowed a book '{book.title}'.")
        else:
            print(f"{book.title} is unavailable right now.")

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)     
            book.update_quantity(1)
            print(f"{self.name} returned a book '{book.title}'.")
        else:
            print(f"{self.name} does not have '{book.title}' borrowed.")    

    def view_borrowed_books(self):
        if self.borrowed_books:
            print(f"{self.name}'s borrowed books:")
            for book in self.borrowed_books:
                print("-->", book.title)            
        else:
            print(f"{self.name} doesn't have any borrowed books.")


class Library():
    def __init__(self, filename='Library.json'):
        self.filename = filename
        self.books = []
        self.users = []
        self.load_from_file()

    def add_book(self, book):
        self.books.append(book)

    def register_user(self, user):
        if any(curr_user.user_id == user.user_id for curr_user in self.users):
            print("A user with this id already exists")
            return
        self.users.append(user)    
        print(f'A new user {user.name} was created!')

    def search_book_by_title(self, title):
        found_books = [book for book in self.books if title.lower() in book.title.lower()]
        return found_books

    def list_books(self):
        if self.books:
            print("Books in our library:")
            for book in self.books:
                book.view_book_info()
        else:
            print("There currently no books in the library :(") 

    def add_new_book(self):
        book_id = int(input("Enter book ID: "))
        if any(book.book_id == book_id for book in self.books):
            print("Book with the same ID already exists, please try another ID.")
            return
        
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        quantity = int(input("Enter the quantity of books: "))
        
        new_book = Book(book_id, title, author, quantity)
        self.add_book(new_book)
        print("Book added successfully!")
        new_book.view_book_info()        

    def save_to_file(self):
        books_data = []
        for book in self.books:
            books_data.append({
                'book_id': book.book_id, 
                'title': book.title,
                'author': book.author,
                'quantity': book.quantity
            })
        
        users_data = []
        for user in self.users:
            borrowed_books_ids = [book.book_id for book in user.borrowed_books]
            users_data.append({
                'user_id': user.user_id,
                'name': user.name,
                'borrowed_books_ids': borrowed_books_ids
            })

        data = {
            "books": books_data, 
            "users": users_data
        }

        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=2)

    def load_from_file(self):
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
                
                self.books = []
                self.users = []

                for book_data in data.get('books', []):
                    book = Book(
                        book_data['book_id'], 
                        book_data['title'], 
                        book_data['author'], 
                        book_data['quantity']
                    )
                    self.books.append(book)

                for user_data in data.get('users', []):
                    user = User(
                        user_data['user_id'],
                        user_data['name']
                    )   
                    self.users.append(user) 
                
                for user_data in data.get('users', []):
                    user = next((u for u in self.users if u.user_id == user_data['user_id']), None)
                    for book_id in user_data.get('borrowed_books_ids', []):
                        book = next((b for b in self.books if b.book_id == book_id), None)
                        if book:
                            user.borrowed_books.append(book)   

        except FileNotFoundError:
            print("No saved file found. Starting fresh.")
            self.books = []
            self.users = []
            return False                    
                 

    
def main():
    library = Library()
    
    if not library.books:
        book1 = Book(1, 'Forbidden colors', 'Yukio Mishima', 2)
        book2 = Book(2, 'Stuart: A Life Backwards', 'Alexander Masters', 1)
        book3 = Book(3, 'How to be Eaten', 'Maria Adelmann', 1)
        book4 = Book(4, 'The Pit', 'Alexandr Kuprin', 4)
        book5 = Book(5, 'Le Petit Prince', 'Antoine de Saint-Exupery', 6)

        library.add_book(book1)
        library.add_book(book2)
        library.add_book(book3)
        library.add_book(book4)
        library.add_book(book5)

        library.save_to_file()

    if not library.users:
        user1 = User(1, 'Ivan Rublyov')
        user2 = User(2, 'Tamila Sagaipova')
        user3 = User(3, 'Tohir Usmonov')
        user4 = User(4, 'Warren Saada')
        user5 = User(5, 'Valentina Ivanova')

        library.register_user(user1)
        library.register_user(user2)
        library.register_user(user3)
        library.register_user(user4)
        library.register_user(user5)

        library.save_to_file()

    while True:
        print("\nWelcome to the Library Management System")
        print("1. View all books")
        print("2. Add books")
        print("3. Search for a book by title")
        print("4. Borrow a book")
        print("5. Return a book")
        print("6. View borrowed books")
        print("7. Add new user")
        print("8. Exit")

        choice = int(input("Enter your choice:"))

        if choice == 1:
            library.list_books()

        elif choice == 2:
            library.add_new_book() 
            library.save_to_file()   

        elif choice == 3:
            title = input('Type in a book title:')
            found_books = library.search_book_by_title(title)
            if found_books:
                for book in found_books:
                    book.view_book_info()
            else:
                print('No books were found :(') 

        elif choice == 4:
            user_id = int(input('User ID:'))
            book_id = int(input('Book ID:'))
            user = next((u for u in library.users if user_id == u.user_id), None)
            book = next((b for b in library.books if book_id == b.book_id), None)

            if user and book:
                user.borrow_book(book)
                library.save_to_file()
            else:
                print('Invalid user or book ID')    

        elif choice == 5:
            user_id = int(input('User ID:'))
            book_id = int(input('Book ID:'))
            user = next((u for u in library.users if user_id == u.user_id), None)
            book = next((b for b in library.books if book_id == b.book_id), None)

            if user and book:
                user.return_book(book)
                library.save_to_file()
            else:
                print('Invalid user or book ID')   

        elif choice == 6:
            user_id = int(input('User ID:'))
            user = next((u for u in library.users if user_id == u.user_id), None)
            if user:
                user.view_borrowed_books()
            else:
                print('Invalid user ID') 

        elif choice == 7:
            user_id = int(input("Enter user id: "))
            name = input("Enter user's name: ")
            user = User(user_id, name)
            library.register_user(user)
            library.save_to_file()

        elif choice == 8:
            print('Come back soon for more books! Bye!')    
            break  

        else:
            print('Invalid choice, please try again.')              

if __name__ == "__main__":
    main() 

            
    

    
