class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book_id, title, author):
        if book_id in self.books:
            raise ValueError("Duplicate Book ID")
        self.books[book_id] = {
            "title": title,
            "author": author,
            "status": "Available"
        }
    def borrow_book(self, book_id):
        if book_id not in self.books:
            raise ValueError("Book not found")
        if self.books[book_id]["status"] == "Borrowed":
            raise ValueError("Book already borrowed")
        self.books[book_id]["status"] = "Borrowed"

    def return_book(self, book_id):
        if book_id not in self.books:
            raise ValueError("Book not found")
        self.books[book_id]["status"] = "Available"
    def generate_report(self):
        report = "Book ID | Title | Author | Status\n"
        report += "-" * 40 + "\n"
        for book_id, info in self.books.items():
            report += f"{book_id} | {info['title']} | {info['author']} | {info['status']}\n"
        return report
