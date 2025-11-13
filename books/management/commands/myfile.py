from django.core.management.base import BaseCommand
from docx import Document
from books.models import Book, Line

class Command(BaseCommand):
    help = "Import a .docx file as a new book with its lines"

    def handle(self, *args, **options):
        filepath = input("Enter the full path of the .docx file: ").strip()
        book_title = input("Enter the book title: ").strip()

        doc = Document(filepath)
        book = Book.objects.create(title=book_title)

        count = 0
        for i, para in enumerate(doc.paragraphs):
            text = para.text.strip()
            if text:  # skip empty lines
                Line.objects.create(book=book, order=i + 1, line=text)
                count += 1

        self.stdout.write(self.style.SUCCESS(f"✅ Added {count} lines for '{book_title}'"))
