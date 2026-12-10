from django.core.exceptions import ValidationError
from django.db import transaction

from .models import Author, Book, Publisher


def save_book_without_form(data, existing=None):
    """Validate and save submitted values using model fields, without Django forms."""
    book = existing or Book()
    errors = {}
    for name in ("title", "author", "price", "edition", "quantity", "pubdate", "rating"):
        field = Book._meta.get_field(name)
        raw_value = data.get(name, "")
        try:
            setattr(book, field.attname, field.clean(raw_value, book))
        except ValidationError as error:
            errors[name] = error.messages

    publisher_field = Book._meta.get_field("publisher")
    publisher_id = data.get("publisher") or None
    try:
        if publisher_id:
            publisher_id = publisher_field.target_field.clean(publisher_id, book)
            if not Publisher.objects.filter(pk=publisher_id).exists():
                raise ValidationError("Select a valid publisher.")
        book.publisher_id = publisher_id
    except ValidationError as error:
        errors["publisher"] = error.messages

    author_ids = data.getlist("authors")
    authors = list(Author.objects.filter(pk__in=author_ids))
    if len(authors) != len(set(author_ids)):
        errors["authors"] = ["Select valid authors."]

    for name, invalid, message in (
        ("price", book.price is not None and book.price < 0, "Price cannot be negative."),
        ("edition", book.edition is not None and book.edition < 1, "Edition must be at least 1."),
        ("quantity", book.quantity is not None and book.quantity < 0, "Quantity cannot be negative."),
        ("rating", book.rating is not None and not 1 <= book.rating <= 5, "Rating must be between 1 and 5."),
    ):
        if invalid:
            errors.setdefault(name, []).append(message)

    try:
        book.full_clean(exclude=["authors"])
    except ValidationError as error:
        for field, messages in error.message_dict.items():
            errors.setdefault(field, []).extend(messages)

    if errors:
        return None, errors

    with transaction.atomic():
        book.save()
        book.authors.set(authors)
    return book, {}\n