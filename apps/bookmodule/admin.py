from django.contrib import admin
from .models import Author, Book, Publisher


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "author", "publisher", "price", "quantity", "rating")
    search_fields = ("title", "author")


admin.site.register(Publisher)
admin.site.register(Author)
