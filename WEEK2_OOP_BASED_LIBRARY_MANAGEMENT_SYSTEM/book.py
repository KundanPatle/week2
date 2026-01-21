class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_borrowed = False

    def to_dict(self):
        return {
            "type": self.__class__.__name__,
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "is_borrowed": self.is_borrowed
        }


class PhysicalBook(Book):
    def __init__(self, book_id, title, author, shelf_no):
        super().__init__(book_id, title, author)
        self.shelf_no = shelf_no

    def to_dict(self):
        data = super().to_dict()
        data["shelf_no"] = self.shelf_no
        return data


class EBook(Book):
    def __init__(self, book_id, title, author, file_size):
        super().__init__(book_id, title, author)
        self.file_size = file_size

    def to_dict(self):
        data = super().to_dict()
        data["file_size"] = self.file_size
        return data
