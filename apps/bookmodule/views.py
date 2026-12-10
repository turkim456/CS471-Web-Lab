from django.http import HttpResponse
from django.shortcuts import render
from django.db.models import Avg, Count, Max, Min, Q, Sum
from .models import Book


def index(request):
    return render(request, "bookmodule/index.html")


def list_books(request):
    return render(request, "bookmodule/list_books.html")


def viewbook(request, bookId):
    return render(request, "bookmodule/one_book.html")


def aboutus(request):
    return render(request, "bookmodule/aboutus.html")


def __getBooksList():
    return [
        {"id": 12344321, "title": "Continuous Delivery", "author": "J.Humble and D. Farley"},
        {"id": 56788765, "title": "Reversing: Secrets of Reverse Engineering", "author": "E. Eilam"},
        {"id": 43211234, "title": "The Hundred-Page Machine Learning Book", "author": "Andriy Burkov"},
    ]


def search_books(request):
    if request.method == "POST":
        keyword = request.POST.get("keyword", "").strip().casefold()
        search_title = request.POST.get("option1")
        search_author = request.POST.get("option2")
        books = [
            book for book in __getBooksList()
            if (search_title and keyword in book["title"].casefold())
            or (search_author and keyword in book["author"].casefold())
        ]
        return render(request, "bookmodule/bookList.html", {"books": books, "keyword": keyword})

    return render(request, "bookmodule/search.html")


def simple_query(request):
    books = Book.objects.filter(title__icontains="and")
    return render(request, "bookmodule/bookList.html", {"books": books})


def complex_query(request):
    books = (
        Book.objects.filter(author__isnull=False, title__icontains="and", edition__gte=2)
        .exclude(price__lte=100)[:10]
    )
    template = "bookmodule/bookList.html" if books else "bookmodule/index.html"
    return render(request, template, {"books": books})


def lab8_task1(request):
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, "bookmodule/lab8_books.html", {"title": "Lab 8 Task 1: Books priced at most 80", "books": books})


def lab8_task2(request):
    books = Book.objects.filter(Q(edition__gt=3) & (Q(title__icontains="qu") | Q(author__icontains="qu")))
    return render(request, "bookmodule/lab8_books.html", {"title": "Lab 8 Task 2: Matching books", "books": books})


def lab8_task3(request):
    books = Book.objects.filter(Q(edition__lte=3) & (~Q(title__icontains="qu") | ~Q(author__icontains="qu")))
    return render(request, "bookmodule/lab8_books.html", {"title": "Lab 8 Task 3: Opposite query", "books": books})


def lab8_task4(request):
    books = Book.objects.order_by("title")
    return render(request, "bookmodule/lab8_books.html", {"title": "Lab 8 Task 4: Books ordered by title", "books": books})


def lab8_task5(request):
    stats = Book.objects.aggregate(
        book_count=Count("id"), total_price=Sum("price"), average_price=Avg("price"),
        maximum_price=Max("price"), minimum_price=Min("price"),
    )
    return render(request, "bookmodule/lab8_statistics.html", {"stats": stats})


def html5_links(request):
    return render(request, "bookmodule/html5_links.html")


def html5_formatting(request):
    return render(request, "bookmodule/html5_formatting.html")


def html5_listing(request):
    return render(request, "bookmodule/html5_listing.html")


def html5_tables(request):
    return render(request, "bookmodule/html5_tables.html")


def index2(request, val1=0):
    return HttpResponse("value1 = " + str(val1), content_type="text/plain")


def invalid_index2(request, val1):
    return HttpResponse("error, expected val1 to be integer", status=400, content_type="text/plain")
