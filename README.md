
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

## Lab 8 advanced queries and relationships

Run `python manage.py migrate` to create the student and address tables. Add addresses and students through Django admin, then open:

- `/books/lab8/task1` for books priced at 80 or less using `Q`.
- `/books/lab8/task2` for books with more than three editions whose title or author contains `qu`.
- `/books/lab8/task3` for books with at most three editions whose title or author does not contain `qu`.
- `/books/lab8/task4` for books ordered by title.
- `/books/lab8/task5` for book count, total, average, maximum, and minimum prices.
- `/users/lab8/task7` for student counts grouped by city.
