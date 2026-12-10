
# Lab 5 HTML examples

The bookmodule app includes four HTML5 examples:

- `/books/html5/links` demonstrates internal and external links and link states.
- `/books/html5/text/formatting` demonstrates nested text formatters.
- `/books/html5/listing` demonstrates nested ordered and unordered lists plus a description list.
- `/books/html5/tables` demonstrates a semantic table with a caption and row and column headers.

Run the Django development server with `python manage.py runserver` and open the routes above.

## Lab 6 book search

Open `/books/search` to search the sample books by title, author, or both. Submit a keyword and choose at least one field to see the matching results.

## Lab 7 Django models and queries

Run `python manage.py migrate` to create the `Book` table and load the three sample books from the lab. The book query examples are available at `/books/simple/query` and `/books/complex/query`. Books can also be added and edited through Django admin.
