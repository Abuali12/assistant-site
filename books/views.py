from django.shortcuts import render, get_object_or_404
from .models import Book,Line, Voice
# Create your views here.
def index(request):
    x= Book.objects.all()
    return render(request, 'books/books.html', {'books': x})

def book(request, book_title):
    book= get_object_or_404(Book,title= book_title)
    book_content=book.lines.all()
    units= Line.objects.filter(is_header=True)
    title=book.title
    grouped= []
    current_voice=None
    current_group= []

    for line in book_content:
        voice= line.voice if not None else None 
        if voice == current_voice:
            current_group.append(line)
        else:
            if current_group:
                grouped.append((current_voice,current_group))
            
            current_voice= voice
            current_group=[line]
    
    if current_group:
        grouped.append((current_voice, current_group))
    context={'group': grouped, 'units':units, 'title': title}
    return render(request, 'books/book.html',context)