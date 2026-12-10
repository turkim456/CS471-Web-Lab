from django.http import HttpResponse
from django.shortcuts import render
from django.db.models import Avg, Count, F, Max, Min, OuterRef, Prefetch, Q, Subquery, Sum, Value, FloatField, ExpressionWrapper
from django.db.models.functions import Coalesce
from .models import Book, Publisher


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


def lab9_task1(request):
    total_stock = Book.objects.aggregate(total=Sum("quantity"))["total"] or 0
    if total_stock:
        books = Book.objects.annotate(availability=ExpressionWrapper(
            100.0 * F("quantity") / Value(total_stock), output_field=FloatField()
        ))
    else:
        books = Book.objects.annotate(availability=Value(0.0, output_field=FloatField()))
    return render(request, "bookmodule/lab9_books.html", {
        "title": "Lab 9 Task 1: Book availability", "books": books, "value_label": "Availability (%)",
        "value_field": "availability", "total_stock": total_stock,
    })


def lab9_task2(request):
    publishers = Publisher.objects.annotate(total_stock=Coalesce(Sum("books__quantity"), Value(0)))
    return render(request, "bookmodule/lab9_publishers.html", {
        "title": "Lab 9 Task 2: Total stock by publisher",
        "rows": [(publisher, [publisher.total_stock], ()) for publisher in publishers],
        "columns": ("Total stock",),
    })


def lab9_task3(request):
    oldest_book = Book.objects.filter(publisher=OuterRef("pk")).order_by("pubdate", "pk")
    publishers = Publisher.objects.annotate(
        oldest_book_title=Subquery(oldest_book.values("title")[:1]),
        oldest_book_date=Subquery(oldest_book.values("pubdate")[:1]),
    ).order_by("name")
    return render(request, "bookmodule/lab9_publishers.html", {
        "title": "Lab 9 Task 3: Oldest book by publisher",
        "rows": [(publisher, [publisher.oldest_book_title, publisher.oldest_book_date], ()) for publisher in publishers],
        "columns": ("Oldest book", "Published"),
    })


def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        average_price=Avg("books__price"), minimum_price=Min("books__price"), maximum_price=Max("books__price")
    ).order_by("name")
    return render(request, "bookmodule/lab9_publishers.html", {
        "title": "Lab 9 Task 4: Price statistics by publisher",
        "rows": [(publisher, [publisher.average_price, publisher.minimum_price, publisher.maximum_price], ()) for publisher in publishers],
        "columns": ("Average price", "Minimum price", "Maximum price"),
    })


def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        highly_rated_count=Count("books", filter=Q(books__rating__gte=4))
    ).prefetch_related(
        Prefetch("books", queryset=Book.objects.filter(rating__gte=4).order_by("title"), to_attr="highly_rated_books")
    ).order_by("name")
    return render(request, "bookmodule/lab9_publishers.html", {
        "title": "Lab 9 Task 5: Highly rated books",
        "rows": [(
            publisher, [publisher.highly_rated_count],
            publisher.highly_rated_books,
        ) for publisher in publishers],
        "columns": ("Highly rated books (rating ≥ 4)",),
        "show_book_details": True,
    })


def lab9_task6(request):
    publishers = Publisher.objects.annotate(qualifying_book_count=Count(
        "books", filter=Q(books__price__gt=50, books__quantity__gte=1, books__quantity__lt=5)
    )).order_by("name")
    return render(request, "bookmodule/lab9_publishers.html", {
        "title": "Lab 9 Task 6: Matching books by publisher",
        "rows": [(publisher, [publisher.qualifying_book_count], ()) for publisher in publishers],
        "columns": ("Matching books",),
    })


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
