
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

## Lab 9 annotations and grouped queries

Run `python manage.py migrate` to add publishers, authors, and sample books with stock, publication dates, and ratings. Open `/books/lab9/task1` through `/books/lab9/task6` for availability percentages, stock totals, the oldest book per publisher, price statistics, highly rated book counts, and filtered book counts. The sample data links books to publishers and authors; more records can be managed through Django admin.

## Lab 10 Django CRUD

Run `python manage.py migrate` to load the sample books, publishers, and authors. Both lab parts provide a list page, add and edit screens, and POST-only deletion:

- Part 1 uses model field validation and saves values without Django forms. Start at `/books/lab9_part1/listbooks`.
- Part 2 uses a `ModelForm` with validation. Start at `/books/lab9_part2/listbooks`.

Each list page links to the other part. Book fields include the display author, price, edition, quantity, publication date, rating, publisher, and linked authors.

## Lab 11 Django forms and file handling

Install dependencies with `pip install -r requirements.txt`, then run `python manage.py migrate` and `python manage.py runserver`. Open the Lab 11 activities at:

- `/users/lab11/students` to add, edit, and delete students and their one-to-one-per-student address assignment (create an address before creating a student).
- `/users/lab11/many-to-many` to manage students and addresses with a many-to-many relationship; choose multiple addresses on the student form.
- `/users/lab11/photos` to upload and view student images. Uploaded files are stored under `media/student_photos/` during development.

All records can also be managed through Django admin. Image forms use multipart encoding, `request.FILES`, an `ImageField`, and the development media URL configuration.
