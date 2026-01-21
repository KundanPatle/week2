import json
import os
from book import PhysicalBook, EBook
from user import User

DATA_FILE = "library_data.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return {}, {}

    with open(DATA_FILE, "r") as f:
        data = json.load(f)

    books = {}
    users = {}

    for b in data["books"]:
        if b["type"] == "PhysicalBook":
            book = PhysicalBook(b["book_id"], b["title"], b["author"], b["shelf_no"])
        else:
            book = EBook(b["book_id"], b["title"], b["author"], b["file_size"])
        book.is_borrowed = b["is_borrowed"]
        books[book.book_id] = book

    for u in data["users"]:
        user = User(u["user_id"], u["name"])
        user.borrowed_books = u["borrowed_books"]
        users[user.user_id] = user

    return books, users


def save_data(books, users):
    with open(DATA_FILE, "w") as f:
        json.dump({
            "books": [b.to_dict() for b in books.values()],
            "users": [u.to_dict() for u in users.values()]
        }, f, indent=4)
