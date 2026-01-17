import unittest
from src.library import Library

class TestLibrary(unittest.TestCase):

    def setUp(self):
        self.lib = Library()

    # ---------- Sprint 1 ----------
    def test_add_book_success(self):
        self.lib.add_book("B1", "Python", "Guido")
        self.assertIn("B1", self.lib.books)

    def test_duplicate_book(self):
        self.lib.add_book("B1", "Python", "Guido")
        with self.assertRaises(ValueError):
            self.lib.add_book("B1", "Java", "James")

    # ---------- Sprint 2 ----------
    def test_borrow_book(self):
        self.lib.add_book("B1", "Python", "Guido")
        self.lib.borrow_book("B1")
        self.assertEqual(self.lib.books["B1"]["status"], "Borrowed")

    def test_borrow_unavailable_book(self):
        self.lib.add_book("B1", "Python", "Guido")
        self.lib.borrow_book("B1")
        with self.assertRaises(ValueError):
            self.lib.borrow_book("B1")

    def test_return_book(self):
        self.lib.add_book("B1", "Python", "Guido")
        self.lib.borrow_book("B1")
        self.lib.return_book("B1")
        self.assertEqual(self.lib.books["B1"]["status"], "Available")

    # ---------- Sprint 3 ----------
    def test_report_contains_header(self):
        report = self.lib.generate_report()
        self.assertIn("Book ID | Title | Author | Status", report)

    def test_report_contains_book_entry(self):
        self.lib.add_book("B1", "Python", "Guido")
        report = self.lib.generate_report()
        self.assertIn("B1", report)

if __name__ == "__main__":
    unittest.main()

