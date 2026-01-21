from storage import load_data, save_data


class Library:
    def __init__(self):
        self.books, self.users = load_data()

    def add_book(self, book):
        self.books[book.book_id] = book
        save_data(self.books, self.users)

    def add_user(self, user):
        self.users[user.user_id] = user
        save_data(self.books, self.users)

    def search_book(self, keyword):
        for book in self.books.values():
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                print(book.book_id, "-", book.title, "-", book.author)

    def borrow_book(self, user_id, book_id):
        book = self.books.get(book_id)
        user = self.users.get(user_id)

        if book and user and not book.is_borrowed:
            book.is_borrowed = True
            user.borrowed_books.append(book_id)
            save_data(self.books, self.users)
            print("Book borrowed successfully")

    def return_book(self, user_id, book_id):
        book = self.books.get(book_id)
        user = self.users.get(user_id)

        if book and user and book_id in user.borrowed_books:
            book.is_borrowed = False
            user.borrowed_books.remove(book_id)
            save_data(self.books, self.users)
            print("Book returned successfully")
