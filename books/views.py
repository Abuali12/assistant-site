from django.shortcuts import render, get_object_or_404, redirect
from .models import Book,Lesson
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .forms import BookForm, LessonForm
from login.models import Profile
import os
# Create your views here.
def books(request):
    books= Book.objects.all()
    context= {'books': books}
    return render(request, 'books/books.html', context)

def book(request, book_title):
    book= get_object_or_404(Book,title= book_title)
    lessons=book.lessons.all()
    print(lessons)
    context= {'lessons': lessons, 'book': book}
    return render(request, 'books/book.html',context)

def lesson(request, book_title, lesson_title):
    lesson= get_object_or_404(Lesson, title=lesson_title)
    context= {'lesson': lesson, 'book_title':book_title}
    return render(request, 'books/lesson.html', context)

@login_required
def mybooks(request):
    books=Book.objects.filter(book_organizer= request.user)
    context= {'books': books}
    return render(request, 'books/mybooks.html', context)

@login_required
def mylessons(request, book_title):
    book=get_object_or_404(Book, title= book_title)
    lessons= book.lessons.all()
    context={'lessons': lessons, 'title': book_title}
    return render(request, 'books/mylessons.html', context)

@login_required
def add_lesson(request, book_title):
    book= get_object_or_404(Book, title=book_title)
    if request.method == "POST":
        form= LessonForm(request.POST, request.FILES)
        if form.is_valid():
            lesson=form.save(commit=False)
            lesson.book= book
            lesson.save()
            return redirect('book', book_title)
    else:
        form= LessonForm()

    context= {'form':form}
    return render(request, 'books/add_lesson.html', context)

@login_required
def edit_lesson(request, lesson_title):
    lesson= get_object_or_404(Lesson, title=lesson_title)
    book= lesson.book
    if request.method == "POST":
        form= LessonForm(request.POST, request.FILES, instance=lesson)
        if form.is_valid():
            lesson= form.save()
            return redirect('book', book.title)
    else:
        form= LessonForm(instance=lesson)

    context= {'form':form}
    return render(request, 'books/edit_lesson.html', context)

@login_required
@require_POST
def delete_lesson(request, lesson_title):
    lesson= get_object_or_404(Lesson, title=lesson_title)
    audio_path= lesson.audio.path if lesson.audio else None
    video_path= lesson.video.path if lesson.video else None
    lesson.delete()
    if audio_path and os.path.exists(audio_path):
        os.remove(audio_path)

    if video_path and os.path.exists(video_path):
        os.remove(video_path)

    return render(request, 'books/delete_lesson.html')

@login_required
def add_book(request):
    profile,_= Profile.objects.get_or_create(user= request.user)
    if request.method == 'POST':
        form= BookForm(request.POST, request.FILES, user= request.user)
        if form.is_valid():
            form.save()
            profile.is_teacher=True
            profile.save()
            return redirect('mybooks',)
    else:
        form= BookForm(user= profile.user)

    context= {'form': form}
    return render(request, 'books/add_book.html', context)

@login_required
def edit_book(request, book_title):
    profile,_= Profile.objects.get_or_create(user= request.user)
    book= get_object_or_404(Book, title= book_title)
    if request.method == 'POST':
        form= BookForm(request.POST, request.FILES, user= profile.user, instance= book)
        if form.is_valid():
            book= form.save(commit=False)
            book.organizer= request.user
            book.save()
            return redirect('mybooks')
    else:
        form= BookForm(user= profile.user, instance=book)
    context={'book':book, 'form':form}
    return render(request, 'books/edit_book.html', context)

@login_required
@require_POST
def delete_book(request, book_title):
    book= get_object_or_404(Book, title= book_title)
    image_path= book.image.path if book.image else None
    book.delete()
    if image_path and os.path.exists(image_path):
        os.remove(image_path)
    return redirect('mybooks')

@login_required
def not_teacher(request):
    profile= Profile.objects.get(user= request.user)
    profile.is_teacher= False
    profile.save()
    return redirect('index')